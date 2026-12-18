onerror {quit -code 1}
if {![file exists work]} {vlib work}
vlog rtl/@TOP@.v sim/TB_@TOP@.v
vsim -voptargs=+acc work.TB_@TOP@
if {![batch_mode]} {add wave -r sim:/TB_@TOP@/uut/*}
run -all
