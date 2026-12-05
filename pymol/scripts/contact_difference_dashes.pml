# Run from the repository root.
load data/structures/gr_only.pdb, struct
hide everything
show cartoon, struct
bg_color white
set dash_gap, 0
set dash_width, 3.0
color gray70, struct
distance contact_30_90, struct and chain 0 and resi 30 and name CA, struct and chain 0 and resi 90 and name CA
set dash_color, blue, contact_30_90
label (struct and chain 0 and resi 30 and name CA), "VAL30"
label (struct and chain 0 and resi 90 and name CA), "PRO90"
distance contact_32_210, struct and chain 0 and resi 32 and name CA, struct and chain 0 and resi 210 and name CA
set dash_color, blue, contact_32_210
label (struct and chain 0 and resi 32 and name CA), "LEU32"
label (struct and chain 0 and resi 210 and name CA), "GLN210"
distance contact_35_214, struct and chain 0 and resi 35 and name CA, struct and chain 0 and resi 214 and name CA
set dash_color, red, contact_35_214
label (struct and chain 0 and resi 35 and name CA), "THR35"
label (struct and chain 0 and resi 214 and name CA), "TRP214"
distance contact_36_214, struct and chain 0 and resi 36 and name CA, struct and chain 0 and resi 214 and name CA
set dash_color, red, contact_36_214
label (struct and chain 0 and resi 36 and name CA), "VAL36"
label (struct and chain 0 and resi 214 and name CA), "TRP214"
distance contact_38_87, struct and chain 0 and resi 38 and name CA, struct and chain 0 and resi 87 and name CA
set dash_color, blue, contact_38_87
label (struct and chain 0 and resi 38 and name CA), "LYS38"
label (struct and chain 0 and resi 87 and name CA), "TRP87"
distance contact_39_69, struct and chain 0 and resi 39 and name CA, struct and chain 0 and resi 69 and name CA
set dash_color, red, contact_39_69
label (struct and chain 0 and resi 39 and name CA), "TRP39"
label (struct and chain 0 and resi 69 and name CA), "TYR69"
distance contact_39_214, struct and chain 0 and resi 39 and name CA, struct and chain 0 and resi 214 and name CA
set dash_color, red, contact_39_214
label (struct and chain 0 and resi 39 and name CA), "TRP39"
label (struct and chain 0 and resi 214 and name CA), "TRP214"
distance contact_42_87, struct and chain 0 and resi 42 and name CA, struct and chain 0 and resi 87 and name CA
set dash_color, blue, contact_42_87
label (struct and chain 0 and resi 42 and name CA), "TYR42"
label (struct and chain 0 and resi 87 and name CA), "TRP87"
distance contact_49_64, struct and chain 0 and resi 49 and name CA, struct and chain 0 and resi 64 and name CA
set dash_color, red, contact_49_64
label (struct and chain 0 and resi 49 and name CA), "SER49"
label (struct and chain 0 and resi 64 and name CA), "ARG64"
distance contact_50_53, struct and chain 0 and resi 50 and name CA, struct and chain 0 and resi 53 and name CA
set dash_color, red, contact_50_53
label (struct and chain 0 and resi 50 and name CA), "LEU50"
label (struct and chain 0 and resi 53 and name CA), "ASP53"
distance contact_54_64, struct and chain 0 and resi 54 and name CA, struct and chain 0 and resi 64 and name CA
set dash_color, blue, contact_54_64
label (struct and chain 0 and resi 54 and name CA), "PRO54"
label (struct and chain 0 and resi 64 and name CA), "ARG64"
distance contact_55_64, struct and chain 0 and resi 55 and name CA, struct and chain 0 and resi 64 and name CA
set dash_color, blue, contact_55_64
label (struct and chain 0 and resi 55 and name CA), "PRO55"
label (struct and chain 0 and resi 64 and name CA), "ARG64"
distance contact_56_74, struct and chain 0 and resi 56 and name CA, struct and chain 0 and resi 74 and name CA
set dash_color, blue, contact_56_74
label (struct and chain 0 and resi 56 and name CA), "PRO56"
label (struct and chain 0 and resi 74 and name CA), "ASP74"
distance contact_59_109, struct and chain 0 and resi 59 and name CA, struct and chain 0 and resi 109 and name CA
set dash_color, red, contact_59_109
label (struct and chain 0 and resi 59 and name CA), "ASP59"
label (struct and chain 0 and resi 109 and name CA), "LEU109"
distance contact_60_62, struct and chain 0 and resi 60 and name CA, struct and chain 0 and resi 62 and name CA
set dash_color, red, contact_60_62
label (struct and chain 0 and resi 60 and name CA), "LEU60"
label (struct and chain 0 and resi 62 and name CA), "CYS62"
distance contact_60_77, struct and chain 0 and resi 60 and name CA, struct and chain 0 and resi 77 and name CA
set dash_color, blue, contact_60_77
label (struct and chain 0 and resi 60 and name CA), "LEU60"
label (struct and chain 0 and resi 77 and name CA), "PRO77"
distance contact_60_109, struct and chain 0 and resi 60 and name CA, struct and chain 0 and resi 109 and name CA
set dash_color, red, contact_60_109
label (struct and chain 0 and resi 60 and name CA), "LEU60"
label (struct and chain 0 and resi 109 and name CA), "LEU109"
distance contact_60_110, struct and chain 0 and resi 60 and name CA, struct and chain 0 and resi 110 and name CA
set dash_color, red, contact_60_110
label (struct and chain 0 and resi 60 and name CA), "LEU60"
label (struct and chain 0 and resi 110 and name CA), "TRP110"
distance contact_60_112, struct and chain 0 and resi 60 and name CA, struct and chain 0 and resi 112 and name CA
set dash_color, red, contact_60_112
label (struct and chain 0 and resi 60 and name CA), "LEU60"
label (struct and chain 0 and resi 112 and name CA), "GLN112"
distance contact_61_75, struct and chain 0 and resi 61 and name CA, struct and chain 0 and resi 75 and name CA
set dash_color, blue, contact_61_75
label (struct and chain 0 and resi 61 and name CA), "PHE61"
label (struct and chain 0 and resi 75 and name CA), "GLY75"
distance contact_61_109, struct and chain 0 and resi 61 and name CA, struct and chain 0 and resi 109 and name CA
set dash_color, red, contact_61_109
label (struct and chain 0 and resi 61 and name CA), "PHE61"
label (struct and chain 0 and resi 109 and name CA), "LEU109"
distance contact_61_110, struct and chain 0 and resi 61 and name CA, struct and chain 0 and resi 110 and name CA
set dash_color, red, contact_61_110
label (struct and chain 0 and resi 61 and name CA), "PHE61"
label (struct and chain 0 and resi 110 and name CA), "TRP110"
distance contact_62_64, struct and chain 0 and resi 62 and name CA, struct and chain 0 and resi 64 and name CA
set dash_color, blue, contact_62_64
label (struct and chain 0 and resi 62 and name CA), "CYS62"
label (struct and chain 0 and resi 64 and name CA), "ARG64"
distance contact_67_121, struct and chain 0 and resi 67 and name CA, struct and chain 0 and resi 121 and name CA
set dash_color, blue, contact_67_121
label (struct and chain 0 and resi 67 and name CA), "ASP67"
label (struct and chain 0 and resi 121 and name CA), "ARG121"
distance contact_69_88, struct and chain 0 and resi 69 and name CA, struct and chain 0 and resi 88 and name CA
set dash_color, blue, contact_69_88
label (struct and chain 0 and resi 69 and name CA), "TYR69"
label (struct and chain 0 and resi 88 and name CA), "TYR88"
distance contact_69_91, struct and chain 0 and resi 69 and name CA, struct and chain 0 and resi 91 and name CA
set dash_color, red, contact_69_91
label (struct and chain 0 and resi 69 and name CA), "TYR69"
label (struct and chain 0 and resi 91 and name CA), "TRP91"
distance contact_69_121, struct and chain 0 and resi 69 and name CA, struct and chain 0 and resi 121 and name CA
set dash_color, blue, contact_69_121
label (struct and chain 0 and resi 69 and name CA), "TYR69"
label (struct and chain 0 and resi 121 and name CA), "ARG121"
distance contact_69_123, struct and chain 0 and resi 69 and name CA, struct and chain 0 and resi 123 and name CA
set dash_color, blue, contact_69_123
label (struct and chain 0 and resi 69 and name CA), "TYR69"
label (struct and chain 0 and resi 123 and name CA), "LEU123"
distance contact_69_126, struct and chain 0 and resi 69 and name CA, struct and chain 0 and resi 126 and name CA
set dash_color, blue, contact_69_126
label (struct and chain 0 and resi 69 and name CA), "TYR69"
label (struct and chain 0 and resi 126 and name CA), "CYS126"
distance contact_69_211, struct and chain 0 and resi 69 and name CA, struct and chain 0 and resi 211 and name CA
set dash_color, red, contact_69_211
label (struct and chain 0 and resi 69 and name CA), "TYR69"
label (struct and chain 0 and resi 211 and name CA), "GLN211"
distance contact_72_101, struct and chain 0 and resi 72 and name CA, struct and chain 0 and resi 101 and name CA
set dash_color, blue, contact_72_101
label (struct and chain 0 and resi 72 and name CA), "TRP72"
label (struct and chain 0 and resi 101 and name CA), "TYR101"
distance contact_72_121, struct and chain 0 and resi 72 and name CA, struct and chain 0 and resi 121 and name CA
set dash_color, blue, contact_72_121
label (struct and chain 0 and resi 72 and name CA), "TRP72"
label (struct and chain 0 and resi 121 and name CA), "ARG121"
distance contact_83_85, struct and chain 0 and resi 83 and name CA, struct and chain 0 and resi 85 and name CA
set dash_color, blue, contact_83_85
label (struct and chain 0 and resi 83 and name CA), "VAL83"
label (struct and chain 0 and resi 85 and name CA), "CYS85"
distance contact_85_98, struct and chain 0 and resi 85 and name CA, struct and chain 0 and resi 98 and name CA
set dash_color, blue, contact_85_98
label (struct and chain 0 and resi 85 and name CA), "CYS85"
label (struct and chain 0 and resi 98 and name CA), "GLY98"
distance contact_85_126, struct and chain 0 and resi 85 and name CA, struct and chain 0 and resi 126 and name CA
set dash_color, blue, contact_85_126
label (struct and chain 0 and resi 85 and name CA), "CYS85"
label (struct and chain 0 and resi 126 and name CA), "CYS126"
distance contact_87_93, struct and chain 0 and resi 87 and name CA, struct and chain 0 and resi 93 and name CA
set dash_color, red, contact_87_93
label (struct and chain 0 and resi 87 and name CA), "TRP87"
label (struct and chain 0 and resi 93 and name CA), "SER93"
distance contact_89_93, struct and chain 0 and resi 89 and name CA, struct and chain 0 and resi 93 and name CA
set dash_color, red, contact_89_93
label (struct and chain 0 and resi 89 and name CA), "LEU89"
label (struct and chain 0 and resi 93 and name CA), "SER93"
distance contact_89_214, struct and chain 0 and resi 89 and name CA, struct and chain 0 and resi 214 and name CA
set dash_color, red, contact_89_214
label (struct and chain 0 and resi 89 and name CA), "LEU89"
label (struct and chain 0 and resi 214 and name CA), "TRP214"
distance contact_90_93, struct and chain 0 and resi 90 and name CA, struct and chain 0 and resi 93 and name CA
set dash_color, red, contact_90_93
label (struct and chain 0 and resi 90 and name CA), "PRO90"
label (struct and chain 0 and resi 93 and name CA), "SER93"
distance contact_90_210, struct and chain 0 and resi 90 and name CA, struct and chain 0 and resi 210 and name CA
set dash_color, red, contact_90_210
label (struct and chain 0 and resi 90 and name CA), "PRO90"
label (struct and chain 0 and resi 210 and name CA), "GLN210"
distance contact_90_214, struct and chain 0 and resi 90 and name CA, struct and chain 0 and resi 214 and name CA
set dash_color, red, contact_90_214
label (struct and chain 0 and resi 90 and name CA), "PRO90"
label (struct and chain 0 and resi 214 and name CA), "TRP214"
distance contact_91_97, struct and chain 0 and resi 91 and name CA, struct and chain 0 and resi 97 and name CA
set dash_color, red, contact_91_97
label (struct and chain 0 and resi 91 and name CA), "TRP91"
label (struct and chain 0 and resi 97 and name CA), "GLN97"
distance contact_91_126, struct and chain 0 and resi 91 and name CA, struct and chain 0 and resi 126 and name CA
set dash_color, blue, contact_91_126
label (struct and chain 0 and resi 91 and name CA), "TRP91"
label (struct and chain 0 and resi 126 and name CA), "CYS126"
distance contact_91_127, struct and chain 0 and resi 91 and name CA, struct and chain 0 and resi 127 and name CA
set dash_color, blue, contact_91_127
label (struct and chain 0 and resi 91 and name CA), "TRP91"
label (struct and chain 0 and resi 127 and name CA), "GLU127"
distance contact_91_128, struct and chain 0 and resi 91 and name CA, struct and chain 0 and resi 128 and name CA
set dash_color, blue, contact_91_128
label (struct and chain 0 and resi 91 and name CA), "TRP91"
label (struct and chain 0 and resi 128 and name CA), "GLU128"
distance contact_91_210, struct and chain 0 and resi 91 and name CA, struct and chain 0 and resi 210 and name CA
set dash_color, red, contact_91_210
label (struct and chain 0 and resi 91 and name CA), "TRP91"
label (struct and chain 0 and resi 210 and name CA), "GLN210"
distance contact_91_211, struct and chain 0 and resi 91 and name CA, struct and chain 0 and resi 211 and name CA
set dash_color, red, contact_91_211
label (struct and chain 0 and resi 91 and name CA), "TRP91"
label (struct and chain 0 and resi 211 and name CA), "GLN211"
distance contact_91_214, struct and chain 0 and resi 91 and name CA, struct and chain 0 and resi 214 and name CA
set dash_color, red, contact_91_214
label (struct and chain 0 and resi 91 and name CA), "TRP91"
label (struct and chain 0 and resi 214 and name CA), "TRP214"
distance contact_92_95, struct and chain 0 and resi 92 and name CA, struct and chain 0 and resi 95 and name CA
set dash_color, red, contact_92_95
label (struct and chain 0 and resi 92 and name CA), "ALA92"
label (struct and chain 0 and resi 95 and name CA), "VAL95"
distance contact_92_97, struct and chain 0 and resi 92 and name CA, struct and chain 0 and resi 97 and name CA
set dash_color, red, contact_92_97
label (struct and chain 0 and resi 92 and name CA), "ALA92"
label (struct and chain 0 and resi 97 and name CA), "GLN97"
distance contact_138_141, struct and chain 0 and resi 138 and name CA, struct and chain 0 and resi 141 and name CA
set dash_color, red, contact_138_141
label (struct and chain 0 and resi 138 and name CA), "GLU138"
label (struct and chain 0 and resi 141 and name CA), "LEU141"
distance contact_138_142, struct and chain 0 and resi 138 and name CA, struct and chain 0 and resi 142 and name CA
set dash_color, red, contact_138_142
label (struct and chain 0 and resi 138 and name CA), "GLU138"
label (struct and chain 0 and resi 142 and name CA), "LEU142"
distance contact_139_142, struct and chain 0 and resi 139 and name CA, struct and chain 0 and resi 142 and name CA
set dash_color, red, contact_139_142
label (struct and chain 0 and resi 139 and name CA), "GLU139"
label (struct and chain 0 and resi 142 and name CA), "LEU142"
distance contact_139_143, struct and chain 0 and resi 139 and name CA, struct and chain 0 and resi 143 and name CA
set dash_color, red, contact_139_143
label (struct and chain 0 and resi 139 and name CA), "GLU139"
label (struct and chain 0 and resi 143 and name CA), "PHE143"
distance contact_140_143, struct and chain 0 and resi 140 and name CA, struct and chain 0 and resi 143 and name CA
set dash_color, red, contact_140_143
label (struct and chain 0 and resi 140 and name CA), "GLN140"
label (struct and chain 0 and resi 143 and name CA), "PHE143"
distance contact_140_144, struct and chain 0 and resi 140 and name CA, struct and chain 0 and resi 144 and name CA
set dash_color, red, contact_140_144
label (struct and chain 0 and resi 140 and name CA), "GLN140"
label (struct and chain 0 and resi 144 and name CA), "LEU144"
distance contact_143_385, struct and chain 0 and resi 143 and name CA, struct and chain 0 and resi 385 and name CA
set dash_color, blue, contact_143_385
label (struct and chain 0 and resi 143 and name CA), "PHE143"
label (struct and chain 0 and resi 385 and name CA), "PHE385"
distance contact_144_385, struct and chain 0 and resi 144 and name CA, struct and chain 0 and resi 385 and name CA
set dash_color, blue, contact_144_385
label (struct and chain 0 and resi 144 and name CA), "LEU144"
label (struct and chain 0 and resi 385 and name CA), "PHE385"
distance contact_145_198, struct and chain 0 and resi 145 and name CA, struct and chain 0 and resi 198 and name CA
set dash_color, blue, contact_145_198
label (struct and chain 0 and resi 145 and name CA), "TYR145"
label (struct and chain 0 and resi 198 and name CA), "ASP198"
distance contact_147_388, struct and chain 0 and resi 147 and name CA, struct and chain 0 and resi 388 and name CA
set dash_color, red, contact_147_388
label (struct and chain 0 and resi 147 and name CA), "ILE147"
label (struct and chain 0 and resi 388 and name CA), "LEU388"
distance contact_148_194, struct and chain 0 and resi 148 and name CA, struct and chain 0 and resi 194 and name CA
set dash_color, blue, contact_148_194
label (struct and chain 0 and resi 148 and name CA), "TYR148"
label (struct and chain 0 and resi 194 and name CA), "VAL194"
distance contact_148_387, struct and chain 0 and resi 148 and name CA, struct and chain 0 and resi 387 and name CA
set dash_color, red, contact_148_387
label (struct and chain 0 and resi 148 and name CA), "TYR148"
label (struct and chain 0 and resi 387 and name CA), "GLU387"
distance contact_151_393, struct and chain 0 and resi 151 and name CA, struct and chain 0 and resi 393 and name CA
set dash_color, blue, contact_151_393
label (struct and chain 0 and resi 151 and name CA), "GLY151"
label (struct and chain 0 and resi 393 and name CA), "PHE393"
distance contact_152_190, struct and chain 0 and resi 152 and name CA, struct and chain 0 and resi 190 and name CA
set dash_color, blue, contact_152_190
label (struct and chain 0 and resi 152 and name CA), "TYR152"
label (struct and chain 0 and resi 190 and name CA), "ARG190"
distance contact_153_195, struct and chain 0 and resi 153 and name CA, struct and chain 0 and resi 195 and name CA
set dash_color, blue, contact_153_195
label (struct and chain 0 and resi 153 and name CA), "ALA153"
label (struct and chain 0 and resi 195 and name CA), "PHE195"
distance contact_169_413, struct and chain 0 and resi 169 and name CA, struct and chain 0 and resi 413 and name CA
set dash_color, blue, contact_169_413
label (struct and chain 0 and resi 169 and name CA), "PHE169"
label (struct and chain 0 and resi 413 and name CA), "PHE413"
distance contact_203_209, struct and chain 0 and resi 203 and name CA, struct and chain 0 and resi 209 and name CA
set dash_color, red, contact_203_209
label (struct and chain 0 and resi 203 and name CA), "TRP203"
label (struct and chain 0 and resi 209 and name CA), "ALA209"
distance contact_203_220, struct and chain 0 and resi 203 and name CA, struct and chain 0 and resi 220 and name CA
set dash_color, red, contact_203_220
label (struct and chain 0 and resi 203 and name CA), "TRP203"
label (struct and chain 0 and resi 220 and name CA), "TYR220"
distance contact_203_225, struct and chain 0 and resi 203 and name CA, struct and chain 0 and resi 225 and name CA
set dash_color, blue, contact_203_225
label (struct and chain 0 and resi 203 and name CA), "TRP203"
label (struct and chain 0 and resi 225 and name CA), "SER225"
distance contact_204_220, struct and chain 0 and resi 204 and name CA, struct and chain 0 and resi 220 and name CA
set dash_color, red, contact_204_220
label (struct and chain 0 and resi 204 and name CA), "MET204"
label (struct and chain 0 and resi 220 and name CA), "TYR220"
distance contact_204_295, struct and chain 0 and resi 204 and name CA, struct and chain 0 and resi 295 and name CA
set dash_color, blue, contact_204_295
label (struct and chain 0 and resi 204 and name CA), "MET204"
label (struct and chain 0 and resi 295 and name CA), "GLY295"
distance contact_213_218, struct and chain 0 and resi 213 and name CA, struct and chain 0 and resi 218 and name CA
set dash_color, red, contact_213_218
label (struct and chain 0 and resi 213 and name CA), "GLN213"
label (struct and chain 0 and resi 218 and name CA), "LEU218"
distance contact_213_219, struct and chain 0 and resi 213 and name CA, struct and chain 0 and resi 219 and name CA
set dash_color, red, contact_213_219
label (struct and chain 0 and resi 213 and name CA), "GLN213"
label (struct and chain 0 and resi 219 and name CA), "SER219"
distance contact_217_220, struct and chain 0 and resi 217 and name CA, struct and chain 0 and resi 220 and name CA
set dash_color, blue, contact_217_220
label (struct and chain 0 and resi 217 and name CA), "LEU217"
label (struct and chain 0 and resi 220 and name CA), "TYR220"
distance contact_220_223, struct and chain 0 and resi 220 and name CA, struct and chain 0 and resi 223 and name CA
set dash_color, red, contact_220_223
label (struct and chain 0 and resi 220 and name CA), "TYR220"
label (struct and chain 0 and resi 223 and name CA), "SER223"
distance contact_221_227, struct and chain 0 and resi 221 and name CA, struct and chain 0 and resi 227 and name CA
set dash_color, red, contact_221_227
label (struct and chain 0 and resi 221 and name CA), "GLN221"
label (struct and chain 0 and resi 227 and name CA), "ARG227"
distance contact_221_294, struct and chain 0 and resi 221 and name CA, struct and chain 0 and resi 294 and name CA
set dash_color, blue, contact_221_294
label (struct and chain 0 and resi 221 and name CA), "GLN221"
label (struct and chain 0 and resi 294 and name CA), "GLU294"
distance contact_221_295, struct and chain 0 and resi 221 and name CA, struct and chain 0 and resi 295 and name CA
set dash_color, blue, contact_221_295
label (struct and chain 0 and resi 221 and name CA), "GLN221"
label (struct and chain 0 and resi 295 and name CA), "GLY295"
distance contact_222_296, struct and chain 0 and resi 222 and name CA, struct and chain 0 and resi 296 and name CA
set dash_color, blue, contact_222_296
label (struct and chain 0 and resi 222 and name CA), "ASP222"
label (struct and chain 0 and resi 296 and name CA), "CYS296"
distance contact_223_296, struct and chain 0 and resi 223 and name CA, struct and chain 0 and resi 296 and name CA
set dash_color, blue, contact_223_296
label (struct and chain 0 and resi 223 and name CA), "SER223"
label (struct and chain 0 and resi 296 and name CA), "CYS296"
distance contact_226_296, struct and chain 0 and resi 226 and name CA, struct and chain 0 and resi 296 and name CA
set dash_color, blue, contact_226_296
label (struct and chain 0 and resi 226 and name CA), "CYS226"
label (struct and chain 0 and resi 296 and name CA), "CYS296"
distance contact_227_296, struct and chain 0 and resi 227 and name CA, struct and chain 0 and resi 296 and name CA
set dash_color, blue, contact_227_296
label (struct and chain 0 and resi 227 and name CA), "ARG227"
label (struct and chain 0 and resi 296 and name CA), "CYS296"
distance contact_241_391, struct and chain 0 and resi 241 and name CA, struct and chain 0 and resi 391 and name CA
set dash_color, blue, contact_241_391
label (struct and chain 0 and resi 241 and name CA), "TYR241"
label (struct and chain 0 and resi 391 and name CA), "THR391"
distance contact_292_302, struct and chain 0 and resi 292 and name CA, struct and chain 0 and resi 302 and name CA
set dash_color, red, contact_292_302
label (struct and chain 0 and resi 292 and name CA), "GLU292"
label (struct and chain 0 and resi 302 and name CA), "ASN302"
distance contact_293_297, struct and chain 0 and resi 293 and name CA, struct and chain 0 and resi 297 and name CA
set dash_color, red, contact_293_297
label (struct and chain 0 and resi 293 and name CA), "ASP293"
label (struct and chain 0 and resi 297 and name CA), "TRP297"
distance contact_294_297, struct and chain 0 and resi 294 and name CA, struct and chain 0 and resi 297 and name CA
set dash_color, red, contact_294_297
label (struct and chain 0 and resi 294 and name CA), "GLU294"
label (struct and chain 0 and resi 297 and name CA), "TRP297"
distance contact_295_299, struct and chain 0 and resi 295 and name CA, struct and chain 0 and resi 299 and name CA
set dash_color, red, contact_295_299
label (struct and chain 0 and resi 295 and name CA), "GLY295"
label (struct and chain 0 and resi 299 and name CA), "ARG299"
distance contact_303_371, struct and chain 0 and resi 303 and name CA, struct and chain 0 and resi 371 and name CA
set dash_color, red, contact_303_371
label (struct and chain 0 and resi 303 and name CA), "MET303"
label (struct and chain 0 and resi 371 and name CA), "MET371"
distance contact_306_371, struct and chain 0 and resi 306 and name CA, struct and chain 0 and resi 371 and name CA
set dash_color, red, contact_306_371
label (struct and chain 0 and resi 306 and name CA), "TRP306"
label (struct and chain 0 and resi 371 and name CA), "MET371"
distance contact_307_371, struct and chain 0 and resi 307 and name CA, struct and chain 0 and resi 371 and name CA
set dash_color, red, contact_307_371
label (struct and chain 0 and resi 307 and name CA), "LEU307"
label (struct and chain 0 and resi 371 and name CA), "MET371"
distance contact_314_368, struct and chain 0 and resi 314 and name CA, struct and chain 0 and resi 368 and name CA
set dash_color, red, contact_314_368
label (struct and chain 0 and resi 314 and name CA), "LEU314"
label (struct and chain 0 and resi 368 and name CA), "ALA368"
distance contact_330_334, struct and chain 0 and resi 330 and name CA, struct and chain 0 and resi 334 and name CA
set dash_color, blue, contact_330_334
label (struct and chain 0 and resi 330 and name CA), "ILE330"
label (struct and chain 0 and resi 334 and name CA), "LYS334"
distance contact_331_334, struct and chain 0 and resi 331 and name CA, struct and chain 0 and resi 334 and name CA
set dash_color, blue, contact_331_334
label (struct and chain 0 and resi 331 and name CA), "VAL331"
label (struct and chain 0 and resi 334 and name CA), "LYS334"
distance contact_331_335, struct and chain 0 and resi 331 and name CA, struct and chain 0 and resi 335 and name CA
set dash_color, blue, contact_331_335
label (struct and chain 0 and resi 331 and name CA), "VAL331"
label (struct and chain 0 and resi 335 and name CA), "LEU335"
distance contact_332_335, struct and chain 0 and resi 332 and name CA, struct and chain 0 and resi 335 and name CA
set dash_color, blue, contact_332_335
label (struct and chain 0 and resi 332 and name CA), "VAL332"
label (struct and chain 0 and resi 335 and name CA), "LEU335"
distance contact_333_335, struct and chain 0 and resi 333 and name CA, struct and chain 0 and resi 335 and name CA
set dash_color, blue, contact_333_335
label (struct and chain 0 and resi 333 and name CA), "SER333"
label (struct and chain 0 and resi 335 and name CA), "LEU335"
distance contact_335_337, struct and chain 0 and resi 335 and name CA, struct and chain 0 and resi 337 and name CA
set dash_color, blue, contact_335_337
label (struct and chain 0 and resi 335 and name CA), "LEU335"
label (struct and chain 0 and resi 337 and name CA), "ALA337"
distance contact_337_345, struct and chain 0 and resi 337 and name CA, struct and chain 0 and resi 345 and name CA
set dash_color, blue, contact_337_345
label (struct and chain 0 and resi 337 and name CA), "ALA337"
label (struct and chain 0 and resi 345 and name CA), "ILE345"
distance contact_367_387, struct and chain 0 and resi 367 and name CA, struct and chain 0 and resi 387 and name CA
set dash_color, blue, contact_367_387
label (struct and chain 0 and resi 367 and name CA), "PHE367"
label (struct and chain 0 and resi 387 and name CA), "GLU387"
distance contact_367_390, struct and chain 0 and resi 367 and name CA, struct and chain 0 and resi 390 and name CA
set dash_color, blue, contact_367_390
label (struct and chain 0 and resi 367 and name CA), "PHE367"
label (struct and chain 0 and resi 390 and name CA), "PHE390"
distance contact_370_383, struct and chain 0 and resi 370 and name CA, struct and chain 0 and resi 383 and name CA
set dash_color, blue, contact_370_383
label (struct and chain 0 and resi 370 and name CA), "VAL370"
label (struct and chain 0 and resi 383 and name CA), "LYS383"
distance contact_371_375, struct and chain 0 and resi 371 and name CA, struct and chain 0 and resi 375 and name CA
set dash_color, blue, contact_371_375
label (struct and chain 0 and resi 371 and name CA), "MET371"
label (struct and chain 0 and resi 375 and name CA), "ALA375"
distance contact_372_375, struct and chain 0 and resi 372 and name CA, struct and chain 0 and resi 375 and name CA
set dash_color, blue, contact_372_375
label (struct and chain 0 and resi 372 and name CA), "ASP372"
label (struct and chain 0 and resi 375 and name CA), "ALA375"
distance contact_372_380, struct and chain 0 and resi 372 and name CA, struct and chain 0 and resi 380 and name CA
set dash_color, blue, contact_372_380
label (struct and chain 0 and resi 372 and name CA), "ASP372"
label (struct and chain 0 and resi 380 and name CA), "ARG380"
distance contact_372_383, struct and chain 0 and resi 372 and name CA, struct and chain 0 and resi 383 and name CA
set dash_color, blue, contact_372_383
label (struct and chain 0 and resi 372 and name CA), "ASP372"
label (struct and chain 0 and resi 383 and name CA), "LYS383"
distance contact_386_391, struct and chain 0 and resi 386 and name CA, struct and chain 0 and resi 391 and name CA
set dash_color, red, contact_386_391
label (struct and chain 0 and resi 386 and name CA), "THR386"
label (struct and chain 0 and resi 391 and name CA), "THR391"
distance contact_387_390, struct and chain 0 and resi 387 and name CA, struct and chain 0 and resi 390 and name CA
set dash_color, blue, contact_387_390
label (struct and chain 0 and resi 387 and name CA), "GLU387"
label (struct and chain 0 and resi 390 and name CA), "PHE390"
distance contact_387_392, struct and chain 0 and resi 387 and name CA, struct and chain 0 and resi 392 and name CA
set dash_color, red, contact_387_392
label (struct and chain 0 and resi 387 and name CA), "GLU387"
label (struct and chain 0 and resi 392 and name CA), "SER392"
distance contact_388_390, struct and chain 0 and resi 388 and name CA, struct and chain 0 and resi 390 and name CA
set dash_color, blue, contact_388_390
label (struct and chain 0 and resi 388 and name CA), "LEU388"
label (struct and chain 0 and resi 390 and name CA), "PHE390"
distance contact_388_391, struct and chain 0 and resi 388 and name CA, struct and chain 0 and resi 391 and name CA
set dash_color, blue, contact_388_391
label (struct and chain 0 and resi 388 and name CA), "LEU388"
label (struct and chain 0 and resi 391 and name CA), "THR391"
distance contact_417_422, struct and chain 0 and resi 417 and name CA, struct and chain 0 and resi 422 and name CA
set dash_color, blue, contact_417_422
label (struct and chain 0 and resi 417 and name CA), "TRP417"
label (struct and chain 0 and resi 422 and name CA), "LEU422"
distance contact_418_421, struct and chain 0 and resi 418 and name CA, struct and chain 0 and resi 421 and name CA
set dash_color, red, contact_418_421
label (struct and chain 0 and resi 418 and name CA), "GLU418"
label (struct and chain 0 and resi 421 and name CA), "ARG421"
