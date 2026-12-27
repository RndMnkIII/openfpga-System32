// SPDX-License-Identifier: GPL-3.0-or-later
// Button layout for the 3- and 6-button games, SNAC pads only (fx bitstream, macro AN_REMAP).
// Pocket key word: 4 A, 5 B, 6 X, 7 Y, 8 L, 9 R, 10 L2, 11 R2.
// Output: bits 4..9 = game buttons 1..6, bit 10 = SERVICE, bit 11 = TEST (fx_controls reads them there).
//   PSX: 1 square, 2 cross, 3 circle, 4 L1, 5 triangle, 6 R1, service L2, test R2
//   N64: 1 A, 2 C-down, 3 C-right, 4 B, 5 C-left, 6 C-up, service L, test R
`default_nettype none
module analogizer_remap (
    input  wire        psx, n64,     // pad family; any other SNAC type passes through
    input  wire [1:0]  layout,       // 0 none, 1 three buttons, 2 six buttons
    input  wire [15:0] i,
    output wire [15:0] o
);
    // {service/test, buttons 6..1}
    wire [7:0] p = {i[11], i[10], i[9], i[6], i[8], i[4], i[5], i[7]};
    wire [7:0] n = {i[9], i[8], i[7], i[6], i[5], i[11], i[10], i[4]};
    wire [7:0] m = n64 ? n : p;
    wire       on = layout != 2'd0 && (psx || n64);
    wire [2:0] hi = layout == 2'd2 ? m[5:3] : 3'd0;
    assign o = on ? {i[15:12], m[7:6], hi, m[2:0], i[3:0]} : i;
endmodule
`default_nettype wire
