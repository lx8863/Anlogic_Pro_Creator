`timescale 1ns/1ps
module TB_@TOP@;
    reg clk = 0;
    reg rst_n = 0;
    wire [7:0] leds;
    always #10 clk = ~clk;
    @TOP@ #(.PERIOD(3)) uut (.CLK(clk), .RSTn(rst_n), .LED_Out(leds));
    integer i;
    initial begin
        repeat (2) @(negedge clk);
        rst_n = 1;
        for (i = 0; i <= 8; i = i + 1) begin
            if (leds !== (8'h01 << (i % 8))) begin
                $display("FAIL step %0d", i);
                $finish;
            end
            repeat (3) @(negedge clk);
        end
        $display("PASS TB_@TOP@");
        $finish;
    end
endmodule
