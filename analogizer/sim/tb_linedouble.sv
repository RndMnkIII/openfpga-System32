// SPDX-License-Identifier: GPL-3.0-or-later
// Feeds System 32 timing (clk_sys/7.5 = 320 px, clk_sys/6 = 416 px; 3072 clk per line, 262 lines) and checks that every
// doubled line carries the previous source line, all pixels, in order, twice.
`timescale 1ns/1ps
module tb;
    reg clk = 0; always #5 clk = ~clk;
    reg ce = 0, hs = 0, vs = 0, hb = 1, vb = 0;
    reg [23:0] rgb = 0;
    wire [23:0] o_rgb; wire o_hs, o_vs, o_de;
    analogizer_linedouble dut (.clk(clk), .ce(ce), .rgb(rgb), .hs(hs), .vs(vs), .hb(hb), .vb(vb), .scanlines(2'd0),
        .o_rgb(o_rgb), .o_hs(o_hs), .o_vs(o_vs), .o_de(o_de));
    integer errors = 0, width, per2, line, t, x, acc, lines_ok;
    // pixel pattern: {line[5:0], x[8:0]} spread over the 6 MSBs of each channel
    function [23:0] pat(input integer l, input integer px);
        reg [17:0] v; begin v = {l[8:0], px[8:0]}; pat = {v[17:12], 2'b0, v[11:6], 2'b0, v[5:0], 2'b0}; end
    endfunction
    integer got = 0; reg de_q = 0; integer exp_line = -1;
    wire [17:0] ov = {o_rgb[23:18], o_rgb[15:10], o_rgb[7:2]};
    always @(posedge clk) begin
        de_q <= o_de;
        if (o_de && (!de_q || ov[8:0] != prev[8:0])) begin
            if (ov[8:0] != got[8:0] || ov[17:9] != exp_line[8:0]) errors = errors + 1;
            got = got + 1;
        end
        prev <= ov;
        if (de_q && !o_de) begin
            if (got != width) errors = errors + 1; else lines_ok = lines_ok + 1;
            got = 0;
        end
    end
    reg [17:0] prev = 0;
    task run(input integer w, input integer twice_period);
        integer l, c, px, next2;
        begin
            width = w; per2 = twice_period; lines_ok = 0; errors = 0;
            for (l = 0; l < 12; l = l + 1) begin
                px = 0; next2 = 2 * 400;
                for (c = 0; c < 3072; c = c + 1) begin
                    @(negedge clk);
                    hs = c < 225;
                    ce = 0;
                    if (2 * c >= next2 && px < w) begin ce = 1; rgb = pat(l, px); hb = 0; px = px + 1; next2 = next2 + per2; end
                    if (px == w && 2 * c >= next2) hb = 1;
                    if (c == 8) exp_line = l - 1;
                end
                if (l == 2) begin errors = 0; lines_ok = 0; end   // warm-up
            end
            $display("width %0d: %0d doubled lines checked, %0d errors", w, lines_ok, errors);
            if (errors != 0 || lines_ok < 16) $fatal(1, "FAIL");
        end
    endtask
    initial begin run(320, 15); run(416, 12); $display("PASS"); $finish; end
endmodule
