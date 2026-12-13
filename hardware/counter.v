`default_nettype none

// Counts every valid letter (COUNT_ALL=1) or codes equal to match_code.
module counter #(
    parameter COUNT_ALL = 0
) (
    input  wire        clk,
    input  wire        rst,
    input  wire        valid,
    input  wire [15:0] code,
    input  wire [15:0] match_code,
    output reg  [15:0] count
);

  always @(posedge clk) begin
    if (rst) count <= 16'd0;
    else if (valid && (COUNT_ALL || code == match_code)) count <= count + 16'd1;
  end

endmodule

`default_nettype wire
