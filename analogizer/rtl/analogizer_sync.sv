// SPDX-License-Identifier: GPL-3.0-or-later
// Synchronizer: 3 stages, or 2 (STAGES = 2) on the wide controller buses to save logic.
// Shift register inference is disabled so that the stages remain named
// registers (the .sdc false paths point at stage_1).
`default_nettype none
(* altera_attribute = "-name AUTO_SHIFT_REGISTER_RECOGNITION OFF" *)
module analogizer_sync #(parameter integer WIDTH = 1, parameter integer STAGES = 3) (
    input  wire             clk,
    input  wire [WIDTH-1:0] i,
    output reg  [WIDTH-1:0] o
);
    reg [WIDTH-1:0] stage_1;
    always @(posedge clk) stage_1 <= i;
    generate if (STAGES == 2) begin : g_two
        always @(posedge clk) o <= stage_1;
    end else begin : g_three
        reg [WIDTH-1:0] stage_2;
        always @(posedge clk) {o, stage_2} <= {stage_2, stage_1};
    end endgenerate
endmodule
`default_nettype wire
