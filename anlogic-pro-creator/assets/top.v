module @TOP@ #(parameter integer PERIOD = 5000000) (
    input wire CLK,
    input wire RSTn,
    output reg [7:0] LED_Out
);
    reg [31:0] cycles;
    always @(posedge CLK or negedge RSTn) begin
        if (!RSTn) begin
            cycles <= 0;
            LED_Out <= 8'h01;
        end else if (cycles == PERIOD - 1) begin
            cycles <= 0;
            LED_Out <= {LED_Out[6:0], LED_Out[7]};
        end else begin
            cycles <= cycles + 1;
        end
    end
endmodule
