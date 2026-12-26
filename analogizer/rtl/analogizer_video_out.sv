// SPDX-License-Identifier: GPL-3.0-or-later
// System 32 variant (lighter line doubler, YPbPr at 31 kHz). Output encoding towards the Analogizer DAC (RGBS, RGsB, YPbPr, Y/C,
// scandoubler and SVGA). Original integration by @RndMnkIII.
// Reuses the vga_out, yc_out_legacy, scandoubler_2 and
// scanlines_analogizer modules.
//
// Pin assignment (Analogizer):  Y/G -> G, Pr/C -> R, Pb -> B.
// RGsB and YPbPr output sync on the DAC SYNC pin: SOG switch ON.
`default_nettype none
module analogizer_video_out #(
    parameter integer LINE_LENGTH = 320,
    parameter EN_NATIVE = 1'b1,
    parameter EN_DOUBLER = 1'b1,
    parameter EN_YPBPR = 1'b1,
    parameter EN_YC = 1'b1,
    parameter [39:0] NTSC_PHASE_INC = 40'd0,
    parameter [39:0] PAL_PHASE_INC = 40'd0,
    parameter [26:0] COLORBURST_RANGE = 27'd0
)(
    input  wire        clk,               // clk_vo = DAC clock
    input  wire [3:0]  video_type,        // quasi-static
    input  wire [1:0]  path,              // 0 native, 1 scandoubler, 2 frame buffer

    input  wire        ce_pix,
    input  wire [23:0] rgb,
    input  wire        hs, vs, hb, vb,

    input  wire [23:0] fb_rgb,
    input  wire        fb_hs, fb_vs, fb_cs, fb_de,

    output reg  [5:0]  dac_r, dac_g, dac_b,
    output reg         dac_hs, dac_vs, dac_blank_n,
    output wire        dac_de             // for the SMS read window
);
    // ------------------------------------- native path
    wire hs_fix, vs_fix;
    sync_fix u_sh (clk, hs, hs_fix);
    sync_fix u_sv (clk, vs, vs_fix);

    reg [23:0] n_rgb = 24'd0;
    reg        ce = 1'b0, n_hs = 1'b0, n_vs = 1'b0, n_hb = 1'b1, n_vb = 1'b1, old_ce = 1'b0;
    always @(posedge clk) begin
        old_ce <= ce_pix;
        ce <= 1'b0;
        if (~old_ce & ce_pix) begin
            ce <= 1'b1;
            n_hs <= hs_fix;
            if (~n_hs & hs_fix) n_vs <= vs_fix;
            n_rgb <= rgb;
            n_hb <= hb;
            if (n_hb & ~hb) n_vb <= vb;
        end
    end
    wire n_de = EN_NATIVE && !(n_hb || n_vb);
    // Composite sync: during VS the HS pulses appear inverted (serration)
    wire n_cs = ~(n_hs ^ n_vs);

    // ------------------------------------- line doubler
    wire [23:0] d_rgb;
    wire        d_hs, d_vs, d_de;
    reg  [1:0]  sl = 2'd0;
    always @(posedge clk) sl <= (video_type >= 4'd5 && video_type <= 4'd8) ? 2'(video_type - 4'd5) : 2'd0;
    generate if (EN_DOUBLER) begin : g_dbl
        analogizer_linedouble u_ld (
            .clk(clk), .ce(ce), .rgb(n_rgb), .hs(n_hs), .vs(n_vs), .hb(n_hb), .vb(n_vb),
            .scanlines(sl), .o_rgb(d_rgb), .o_hs(d_hs), .o_vs(d_vs), .o_de(d_de)
        );
    end else begin : g_nodbl
        assign d_rgb = 24'd0; assign d_hs = 1'b0; assign d_vs = 1'b0; assign d_de = 1'b0;
    end endgenerate

    wire dbl = path == 2'd1;
    wire [23:0] s_rgb = dbl ? d_rgb : (n_de ? n_rgb : 24'd0);
    wire        s_de  = dbl ? d_de : n_de;
    wire        s_cs  = dbl ? ~(d_hs ^ d_vs) : n_cs;
    // ------------------------------------- YPbPr
    wire [23:0] ypp;
    wire        ypp_cs, ypp_de;
    generate if (EN_YPBPR) begin : g_ypbpr
        vga_out u_ypbpr (
            .clk(clk), .ypbpr_en(1'b1), .hsync(1'b0), .vsync(1'b0), .csync(s_cs), .de(s_de),
            .din(s_de ? s_rgb : 24'd0), .dout(ypp), .hsync_o(), .vsync_o(), .csync_o(ypp_cs), .de_o(ypp_de)
        );
    end else begin : g_noypbpr
        assign ypp = 24'd0; assign ypp_cs = 1'b1; assign ypp_de = 1'b0;
    end endgenerate

    // ------------------------------------- Y/C
    wire [23:0] yc;
    wire        yc_cs;
    wire        pal = video_type == 4'd4;
    generate if (EN_YC) begin : g_yc
        reg [39:0] phase = 40'd0;
        always @(posedge clk) phase <= pal ? PAL_PHASE_INC : NTSC_PHASE_INC;
        yc_out_legacy u_yc (
            .clk(clk), .PAL_EN(pal), .PHASE_INC(phase), .COLORBURST_RANGE(COLORBURST_RANGE),
            .CHRADD(5'd0), .CHRMUL(5'd0), .MULFLAG(1'b0),
            .hsync(n_hs), .vsync(n_vs), .csync(n_cs), .din(n_de ? n_rgb : 24'd0), .dout(yc),
            .hsync_o(), .vsync_o(), .csync_o(yc_cs)
        );
    end else begin : g_noyc
        assign yc = 24'd0; assign yc_cs = 1'b1;
    end endgenerate

    reg de_q;
    assign dac_de = de_q;

    always @(*) begin
        dac_r = s_rgb[23:18] & {6{s_de}};
        dac_g = s_rgb[15:10] & {6{s_de}};
        dac_b = s_rgb[7:2]   & {6{s_de}};
        dac_hs = s_cs; dac_vs = 1'b1; dac_blank_n = s_de; de_q = s_de;
        case (video_type)
            4'd1: begin                        // RGsB
                dac_hs = 1'b1; dac_vs = s_cs;
            end
            4'd2: if (EN_YPBPR) begin          // YPbPr, 15 kHz or 31 kHz
                dac_r = ypp[23:18]; dac_g = ypp[15:10]; dac_b = ypp[7:2];
                dac_hs = 1'b1; dac_vs = ypp_cs; dac_blank_n = 1'b1; de_q = ypp_de;
            end
            4'd3, 4'd4: if (EN_YC) begin       // Y/C: chroma on R, luma on G
                dac_r = yc[23:18]; dac_g = yc[15:10]; dac_b = yc[7:2];
                dac_hs = yc_cs; dac_vs = 1'b1; dac_blank_n = 1'b1;
            end
            4'd5, 4'd6, 4'd7, 4'd8, 4'd9: if (EN_DOUBLER) begin // SVGA: separate syncs, active low (else RGBS)
                dac_hs = ~d_hs; dac_vs = ~d_vs; dac_blank_n = 1'b1;
            end
            default: ;                         // RGBS
        endcase
    end
endmodule
`default_nettype wire
