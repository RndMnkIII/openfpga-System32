// SPDX-License-Identifier: GPL-3.0-or-later
// System 32 variant of the framework's mode select: there is no frame buffer (the core uses both PSRAM chips),
// so the only paths are native 15 kHz and the line doubler (31 kHz): SVGA types 5-9, or YPbPr with "480p".
`default_nettype none
module analogizer_mode_select #(
    parameter EN_NATIVE = 1'b1,
    parameter EN_DOUBLER = 1'b1,
    parameter EN_FB = 1'b0,
    parameter EN_ROTATE = 1'b0,
    parameter [2:0] EN_MODES = 3'b000
)(
    input  wire [3:0] video_type,
    input  wire [1:0] fmt_menu,      // 0 native, 2 480p (YPbPr only)
    input  wire [1:0] rot_menu,
    output wire [1:0] path,          // 0 native, 1 line doubler
    output wire [1:0] mode,
    output wire [1:0] rot
);
    wire is_svga = video_type >= 4'd5 && video_type <= 4'd9;
    wire is_480p = video_type == 4'd2 && fmt_menu == 2'd2;
    assign path = (EN_DOUBLER && (is_svga || is_480p)) ? 2'd1 : 2'd0;
    assign mode = 2'd0;
    assign rot  = 2'd0;
endmodule
`default_nettype wire
