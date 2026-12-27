// SPDX-License-Identifier: GPL-3.0-or-later
// Chip32 loader for RndMnkIII.System32_Analogizer (TEST build).
//
// Chooses the bitstream from two inputs:
//   1. the game's instance JSON (slot 0): core_select.id = profile 0..5
//   2. analogizer.bin (slot 20): SNAC type, bits [4:0]
// Profile 0 (std) with SNAC 0x15 (N64) boots core id 6 (std_n64.rbf_r).
//
// With chip32_vm the program owns all loading, so it loadf's every data slot.
// Note: on Chip32, LD also updates Z, so nothing may sit between a flag-setting
// instruction and its conditional jump.

architecture chip32.vm
output "loader.bin", create

constant slot_game  = 0
constant slot_prog  = 1
constant slot_tiles = 2
constant slot_spr   = 3
constant slot_eedef = 4
constant slot_cfg   = 6
constant slot_snd   = 7
constant slot_save  = 10
constant slot_ana   = 20

constant profile_std = 0
constant core_std_n64 = 6
constant snac_n64 = 0x15

constant host_init = 0x4002

constant rambuf  = 0x1b00
constant jsonmax = 0x400

// vectors: 0x0000 error, 0x0002 start
jp error_handler

// ---- profile from the instance JSON -> r10 ----
ld r14,#err_json
ld r1,#slot_game
open r1,r2                  // r2 = size
jp nz,fail
cmp r2,#jsonmax             // too big for the buffer?
jp z,fail_close
ld r3,r2
lsr r3,#10                  // any bit at or above 1024 -> too big
cmp r3,#0
jp nz,fail_close
ld r3,#rambuf
read r3,r2
jp nz,fail_close
close

ld r5,#rambuf               // r5 = cursor
ld r6,#rambuf
add r6,r2                   // r6 = end
ld r14,#err_select
ld r7,#key_select
call find
jp nz,fail
ld r7,#key_id
call find
jp nz,fail

skip:                       // skip ':' and blanks before the number
cmp r5,r6
jp z,fail
ld.b r10,(r5)
add r5,#1
cmp r10,#0x3A
jp z,skip
cmp r10,#0x20
jp z,skip
sub r10,#0x30               // ids are 0..5: one digit
ld r3,r10
lsr r3,#3                   // anything above 7 is not a digit we expect
cmp r3,#0
jp nz,fail

// ---- SNAC type from analogizer.bin (optional) -> r11 ----
ld r11,#0
ld r1,#slot_ana
queryslot r1                // never open a missing file: it pops the browser
jp nz,choose
ld r1,#slot_ana
open r1,r2
jp nz,choose
ld r3,#rambuf
ld r4,#4
read r3,r4
jp nz,close_cfg
ld.l r11,(rambuf)
and r11,#0x1F
close_cfg:
close

// ---- bitstream ----
choose:
ld r12,r10                  // default: core id = profile
cmp r10,#profile_std
jp nz,load_core
cmp r11,#snac_n64
jp nz,load_core
ld r12,#core_std_n64

load_core:
ld r1,#msg_profile
printf r1
hex.b r10
ld r1,#msg_snac
printf r1
hex.b r11
ld r1,#msg_core
printf r1
hex.b r12
ld r1,#msg_nl
printf r1
core r12

// ---- data slots, in data.json order ----
ld r14,#err_prog
ld r3,#slot_prog
loadf r3
jp nz,fail
ld r14,#err_tiles
ld r3,#slot_tiles
loadf r3
jp nz,fail
ld r14,#err_spr
ld r3,#slot_spr
loadf r3
jp nz,fail

ld r3,#slot_save            // optional: none until the game has saved once
call optional
ld r3,#slot_eedef
call optional

ld r14,#err_cfg
ld r3,#slot_cfg
loadf r3
jp nz,fail
ld r14,#err_snd
ld r3,#slot_snd
loadf r3
jp nz,fail

ld r3,#slot_ana
call optional

ld r0,#host_init
host r0,r0
exit 0

// load slot r3 only if it holds a file
optional:
queryslot r3
jp nz,optional_done
loadf r3
optional_done:
ret

// advance r5 past the next occurrence of the string at r7 (before r6)
// Z=1 found, Z=0 not found
find:
cmp r5,r6
jp z,find_fail
ld r8,r5
ld r9,r7
match:
ld.b r1,(r9)
cmp r1,#0
jp z,find_ok
cmp r8,r6
jp z,find_fail
ld.b r3,(r8)
add r8,#1
add r9,#1
cmp r3,r1
jp z,match
add r5,#1
jp find
find_ok:
ld r5,r8
cmp r5,r5                   // Z=1
ret
find_fail:
ld r3,#1
cmp r3,#0                   // Z=0
ret

fail_close:
close
fail:
printf r14
exit 1
error_handler:
ld r14,#err_generic
jp fail

key_select:
db 34,"core_select",34,0
key_id:
db 34,"id",34,0
msg_profile:
db "profile ",0
msg_snac:
db " snac ",0
msg_core:
db " core ",0
msg_nl:
db 10,0
err_json:
db "Cannot read game JSON",0
err_select:
db "No core_select in game JSON",0
err_prog:
db "Cannot load Program ROM",0
err_tiles:
db "Cannot load Tile ROM",0
err_spr:
db "Cannot load Sprite ROM",0
err_cfg:
db "Cannot load Configuration",0
err_snd:
db "Cannot load Sound ROM",0
err_generic:
db "Chip32 error",0
