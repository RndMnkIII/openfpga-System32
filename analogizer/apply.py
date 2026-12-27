#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Add Analogizer to a Quartus project already prepared by the release scripts (prepare_quartus_d2.py).

  apply.py <project dir>

The released sources are not edited: a patched copy of the profile's core_top is written into the project directory and
d2_core.qip is pointed at it. Every substitution is counted; an unexpected count aborts (the upstream top has changed).
"""
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def need(cond, what):
    if not cond:
        sys.exit(f"apply.py: {what}")


def sub(text, pattern, repl, count, what, flags=0):
    text, n = re.subn(pattern, repl, text, flags=flags)
    need(n == count if count is not None else n > 0, f"{what}: {n} matches, expected {count or 'at least 1'}")
    return text


# Optional build variants, from the AN_OPTS environment variable (space separated; also seed<N>)
OPTS = {
    "noyc": ['VERILOG_MACRO "AN_NO_YC=1"'],
    "non64": ['VERILOG_MACRO "AN_NO_N64=1"'],
    "nopsx": ['VERILOG_MACRO "AN_NO_PSX=1"', 'VERILOG_MACRO "AN_NO_MTAP=1"'],
    "nomtap": ['VERILOG_MACRO "AN_NO_MTAP=1"'],
    "nodbl": ['VERILOG_MACRO "AN_NO_DBL=1"'],
    "pack": ['QII_AUTO_PACKED_REGISTERS "MINIMIZE AREA"', 'FITTER_AGGRESSIVE_ROUTABILITY_OPTIMIZATION ALWAYS'],
    "bal": ['OPTIMIZATION_MODE BALANCED', 'OPTIMIZATION_TECHNIQUE BALANCED'],
    "area": ['OPTIMIZATION_MODE "AGGRESSIVE AREA"', 'OPTIMIZATION_TECHNIQUE AREA',
             'PHYSICAL_SYNTHESIS_REGISTER_DUPLICATION OFF'],
}


def settings():
    out = []
    for o in os.environ.get("AN_OPTS", "").split():
        seed = re.fullmatch(r"seed(\d+)", o)
        need(seed or o in OPTS, f"unknown option {o!r} in AN_OPTS")
        out += [f"SEED {seed[1]}"] if seed else OPTS[o]
    return "".join(f"set_global_assignment -name {s}\n" for s in out)


EARLY = """
// ---- Analogizer (analogizer/apply.py) ----
wire        an_rd_hit, an_blank;
wire [31:0] an_rd_data;
wire [31:0] an_p1_key, an_p2_key, an_p3_key, an_p4_key;
wire [31:0] an_p1_joy, an_p2_joy, an_p3_joy, an_p4_joy;
wire [23:0] an_video_rgb;
// "blank Pocket screen" setting; only during DE so the scaler slot words between lines are kept
assign video_rgb = (an_blank && video_de) ? 24'd0 : an_video_rgb;
"""

LATE = """
// ---- Analogizer (analogizer/apply.py) ----
analogizer u_analogizer (
    .clk_74a(clk_74a), .clk(clk_sys), .clk_vo(clk_sys), .reset_n(reset_n), .pll_locked(pll_locked),
    .bridge_endian_little(bridge_endian_little), .bridge_addr(bridge_addr), .bridge_rd(bridge_rd),
    .bridge_wr(bridge_wr), .bridge_wr_data(bridge_wr_data), .bridge_rd_hit(an_rd_hit), .bridge_rd_data(an_rd_data),
    .ce_pix(ce_pix), .r(an_src[23:16]), .g(an_src[15:8]), .b(an_src[7:0]), .hs(hs), .vs(vs), .hblank(hb), .vblank(vb),
    .pocket_blank_screen(an_blank), .video_type(), .fb_active(),
    .cont1_key(cont1_key), .cont2_key(cont2_key), .cont3_key(cont3_key), .cont4_key(cont4_key),
    .cont1_joy(cont1_joy), .cont2_joy(cont2_joy), .cont3_joy(cont3_joy), .cont4_joy(cont4_joy),
    .p1_key(an_p1_key), .p2_key(an_p2_key), .p3_key(an_p3_key), .p4_key(an_p4_key),
    .p1_joy(an_p1_joy), .p2_joy(an_p2_joy), .p3_joy(an_p3_joy), .p4_joy(an_p4_joy), .p5_key(),
    .kbd_ena(), .kbd_code_new(), .kbd_code(), .mouse_valid(), .mouse_btn(), .mouse_dx(), .mouse_dy(), .mouse_dz(),
    .sms_th(), .gun_game(1'b0), .gun_cal_btn(1'b0), .gun_adj_btn(5'd0), .gun_active(), .gun_two(), .gun_aim_x(),
    .gun_aim_y(), .gun_aim2_x(), .gun_aim2_y(), .gun_fire(), .gun_bomb(), .gun_coin(), .gun_fire2(), .gun_bomb2(),
    .gun_sync_low(),
    .cram0_a(), .cram0_dq(), .cram0_adv_n(), .cram0_ce_n(), .cram0_oe_n(), .cram0_we_n(),
    .cram1_a(), .cram1_dq(), .cram1_adv_n(), .cram1_ce_n(), .cram1_oe_n(), .cram1_we_n(),
    .cart_tran_bank2(cart_tran_bank2), .cart_tran_bank2_dir(cart_tran_bank2_dir),
    .cart_tran_bank3(cart_tran_bank3), .cart_tran_bank3_dir(cart_tran_bank3_dir),
    .cart_tran_bank1(cart_tran_bank1), .cart_tran_bank1_dir(cart_tran_bank1_dir),
    .cart_tran_bank0(cart_tran_bank0), .cart_tran_bank0_dir(cart_tran_bank0_dir),
    .cart_tran_pin30(cart_tran_pin30), .cart_tran_pin30_dir(cart_tran_pin30_dir),
    .cart_pin30_pwroff_reset(cart_pin30_pwroff_reset),
    .cart_tran_pin31(cart_tran_pin31), .cart_tran_pin31_dir(cart_tran_pin31_dir)
);
"""


# fx profile only: SNAC button layout for the 3- and 6-button games (rtl/analogizer_remap.sv, macro AN_REMAP)
def patch_fx_top(text):
    text = sub(text, r"(?m)^assign video_rgb = .*\n", r"\g<0>wire        an_p1_remap;\n", 1, "fx: remap flag")
    text = sub(text, r"\.p5_key\(\),",
               ".p5_key(),\n    // three buttons: DBZ and the soccer games; six: Burning Rival (Holosseum, profile 1 flipped, has two)\n"
               "    .btn_layout(u1_profile == 2'd3 ? 2'd2 : (u1_profile == 2'd1 && !u1_flip) ? 2'd1 : 2'd0), .p1_remap(an_p1_remap),",
               1, "fx: remap ports")
    return sub(text, r"(fx_controls ctl \()", r"\1.snac_op(an_p1_remap), ", 1, "fx: controls instance")


def patch_fx_controls(text):
    text = sub(text, r"(?m)^(\s*input\s+wire\s+clk_74a,.*\n)",
               r"\1    input  wire        snac_op,   // (clk_74a) controller 1 is a remapped SNAC pad: SERVICE / TEST = keys 10 / 11\n",
               1, "fx_controls: port")
    text = sub(text, r"(?m)^(\s*wire\s+\[6:1\] b1 = )",
               "    reg op_m = 1'b0, op_s = 1'b0;\nalways @(posedge clk) begin op_m <= snac_op; op_s <= op_m; end\n"
               "    wire op_key = op_en & ~op_s;   // L / R are taken from the game only when they are the operator keys\n"
               r"\1", 1, "fx_controls: synchroniser")
    text = sub(text, r"q1\[9\] & ~op_en, q1\[8\] & ~op_en", "q1[9] & ~op_key, q1[8] & ~op_key", 1, "fx_controls: buttons 5 / 6")
    return sub(text, r"op_test \| \(op_en & q1\[9\]\), op_svc \| \(op_en & q1\[8\]\)",
               "op_test | (op_en & (op_s ? q1[11] : q1[9])), op_svc | (op_en & (op_s ? q1[10] : q1[8]))", 1,
               "fx_controls: SERVICE / TEST")


def patch(src):
    head = re.search(r"(?m)^module\s+core_top\b", src)
    need(head, "module core_top not found")
    ports = re.compile(r"(?m)^\s*\);").search(src, head.end())
    end = re.compile(r"(?m)^endmodule\b").search(src, ports.end())
    body = src[ports.end():end.start()]

    body = sub(body, r"(?m)^assign\s+cart_(tran|pin30)\w*\s*=.*\n", "", 7, "template cartridge-port assignments")
    video = re.findall(r"u1_video\s+vbridge\s*\(.*?\.rgb\(([^()]+)\)", body, flags=re.S)
    need(len(video) == 1, f"vbridge .rgb(): {len(video)} matches")
    body = sub(body, r"(?<![.\w])cont([1-4])_(key|joy)\b", r"an_p\1_\2", None, "controller words")
    body = sub(body, r"(?<![.\w])video_rgb\b", "an_video_rgb", None, "video_rgb")
    body = sub(body, r"(?m)^(\s*)(32'hF8xxxxxx:)", r"\g<1>" + "32'hF7xxxxxx: bridge_rd_data <= an_rd_data;\n" + r"\1\2",
               1, "bridge read multiplexer")
    late = f"\nwire [23:0] an_src = {video[0].strip()};\n" + LATE
    return src[:ports.end()] + "\n" + EARLY + body + late + src[end.start():]


def main():
    need(len(sys.argv) == 2, "usage: apply.py <project dir>")
    proj = Path(sys.argv[1]).resolve()
    qip = (proj / "d2_core.qip").read_text()
    line = re.findall(r'\[file join \$::quartus\(qip_path\) ([^\]\s]*d2_core_top_\w+\.sv)\]', qip)
    need(len(line) == 1, f"core_top entry in d2_core.qip: {len(line)} matches")
    top = (proj / line[0]).resolve()
    text = patch(top.read_text())
    qip = qip.replace(line[0], '"analogizer_core_top.sv"')
    macros = ""
    if top.name == "d2_core_top_fx.sv":
        ctl = re.findall(r'\[file join \$::quartus\(qip_path\) ([^\]\s]*fx_controls\.sv)\]', qip)
        need(len(ctl) == 1, f"fx_controls entry in d2_core.qip: {len(ctl)} matches")
        text = patch_fx_top(text)
        (proj / "analogizer_fx_controls.sv").write_text(patch_fx_controls((proj / ctl[0]).resolve().read_text()))
        qip = qip.replace(ctl[0], '"analogizer_fx_controls.sv"')
        macros = 'set_global_assignment -name VERILOG_MACRO "AN_REMAP=1"\n'
    (proj / "analogizer_core_top.sv").write_text(text)
    (proj / "d2_core.qip").write_text(qip)
    with open(proj / "ga2_d2.qsf", "a") as f:
        f.write(f"\n# Analogizer\nset_global_assignment -name QIP_FILE {os.path.relpath(HERE / 'analogizer.qip', proj)}\n" + macros + settings())
    print(f"apply.py: {top.name} -> analogizer_core_top.sv")


if __name__ == "__main__":
    main()
