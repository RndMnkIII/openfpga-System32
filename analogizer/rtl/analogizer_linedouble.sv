// SPDX-License-Identifier: GPL-3.0-or-later
// Line doubler for System 32 (320 and 416 pixel lines): two lines of RGB666 in block RAM, no filtering.
// Each source line is read twice at twice the pixel rate while the next one is written.
`default_nettype none
module analogizer_linedouble (
    input  wire        clk,
    input  wire        ce,          // one clk pulse per source pixel
    input  wire [23:0] rgb,
    input  wire        hs, vs, hb, vb,   // active high
    input  wire [1:0]  scanlines,   // 0 off, 1 25 %, 2 50 %, 3 75 %
    output reg  [23:0] o_rgb,
    output reg         o_hs, o_vs, o_de   // syncs active high
);
    reg [17:0] mem [0:1023];
    reg        bank = 1'b0;
    reg [8:0]  waddr = 9'd0;
    reg [9:0]  npix = 10'd0;                 // pixels of the line now being read
    reg [11:0] hcnt = 12'd0, half = 12'd1536, hsw = 12'd112, h0 = 12'd0;
    reg        hs_q = 1'b0, vs_l = 1'b0, first = 1'b1;
    // pixel period: clk cycles spanned by 16 source pixels
    reg [4:0]  m_px = 5'd0;
    reg [8:0]  m_clk = 9'd0, per16 = 9'd120;

    wire hs_rise = hs & ~hs_q;
    wire active  = ~(hb | vb);
    wire we      = ce && active;

    always @(posedge clk) begin
        hs_q <= hs;
        if (hs_q & ~hs) hsw <= hcnt;
        if (~&hcnt) hcnt <= hcnt + 1'd1;
        if (~&m_clk) m_clk <= m_clk + 1'd1;
        if (we) begin
            if (~&waddr) waddr <= waddr + 1'd1;
            if (first) begin h0 <= hcnt; first <= 1'b0; m_clk <= 9'd1; m_px <= 5'd0; end
            else if (m_px != 5'd16) begin
                m_px <= m_px + 1'd1;
                if (m_px == 5'd15) per16 <= m_clk;
            end
        end
        if (hs_rise) begin
            hcnt <= 12'd0;
            half <= {1'b0, hcnt[11:1]} + {11'd0, hcnt[0]};
            npix <= {1'b0, waddr};
            waddr <= 9'd0;
            bank <= ~bank;
            first <= 1'b1;
            vs_l <= vs;
        end
    end
    always @(posedge clk) if (we) mem[{bank, waddr}] <= {rgb[23:18], rgb[15:10], rgb[7:2]};

    // ---------------------------------------------------------------- read side
    reg [11:0] ocnt = 12'd0;
    reg        second = 1'b0, run = 1'b0;
    reg [9:0]  raddr = 10'd0;
    reg [6:0]  acc = 7'd0;
    wire [6:0] thr = {1'b0, per16[8:3]};     // output pixel period in quarter clocks
    wire       line_end = hs_rise || ocnt + 1'd1 >= half;

    reg [17:0] q = 18'd0;
    reg        de_d = 1'b0, hs_d = 1'b0, second_d = 1'b0;
    always @(posedge clk) begin
        if (line_end) begin
            ocnt <= 12'd0; run <= 1'b0; raddr <= 10'd0; acc <= 7'd0;
            second <= hs_rise ? 1'b0 : 1'b1;
        end else begin
            ocnt <= ocnt + 1'd1;
            if (ocnt == {1'b0, h0[11:1]} && npix != 10'd0) run <= 1'b1;
            if (run) begin
                if (acc + 7'd4 >= thr) begin
                    acc <= acc + 7'd4 - thr;
                    raddr <= raddr + 1'd1;
                    if (raddr + 1'd1 == npix) run <= 1'b0;
                end else acc <= acc + 7'd4;
            end
        end
        q <= mem[{~bank, raddr[8:0]}];
        de_d <= run;
        hs_d <= ocnt < {1'b0, hsw[11:1]};
        second_d <= second;
    end

    function automatic [7:0] dim(input [5:0] c, input [1:0] s);
        reg [7:0] v;
        begin
            v = {c, c[5:4]};
            case (s)
                2'd1: dim = v - (v >> 2);
                2'd2: dim = v >> 1;
                2'd3: dim = v >> 2;
                default: dim = v;
            endcase
        end
    endfunction
    wire [1:0] sl = second_d ? scanlines : 2'd0;
    always @(posedge clk) begin
        o_rgb <= de_d ? {dim(q[17:12], sl), dim(q[11:6], sl), dim(q[5:0], sl)} : 24'd0;
        o_de <= de_d;
        o_hs <= hs_d;
        o_vs <= vs_l;
    end
endmodule
`default_nettype wire
