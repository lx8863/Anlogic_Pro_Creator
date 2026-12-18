if {[catch {
    open_project @TOP@.al
    import_device eagle_s20.db -package EG4S20BG256
    elaborate -top @TOP@
    read_adc ../constraints/@TOP@.adc
    optimize_rtl
    read_sdc
    optimize_gate -maparea ../reports/@TOP@_gate.area
    legalize_phy_inst
    export_db ../build/@TOP@_gate.db
    if {$stage eq "build"} {
        place
        route
        report_area -io_info -file ../reports/@TOP@_phy.area
        export_db ../build/@TOP@_pr.db
        bitgen -bit ../build/@TOP@.bit
    }
} reason]} {
    puts "TD failed: $reason"
    exit 1
}
puts "TD_FLOW_COMPLETE"
exit
