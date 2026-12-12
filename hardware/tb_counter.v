`timescale 1ns / 1ps
`default_nettype none

module tb_counter;
  reg clk = 0;
  reg rst = 1;
  reg valid = 0;
  reg [15:0] code = 0;

  wire [15:0] count_all;
  wire [15:0] count_qaf;

  reg [1023:0] path;
  reg [1023:0] tag;
  integer expected;
  integer n;
  integer all_mode;
  integer i;

  reg [15:0] mem[0:8191];

  counter #(
      .COUNT_ALL(1)
  ) dut_all (
      .clk  (clk),
      .rst  (rst),
      .valid(valid),
      .code (code),
      .count(count_all)
  );

  counter #(
      .MATCH(16'h0642),
      .COUNT_ALL(0)
  ) dut_qaf (
      .clk  (clk),
      .rst  (rst),
      .valid(valid),
      .code (code),
      .count(count_qaf)
  );

  always #5 clk = ~clk;

  initial begin
    if (!$value$plusargs("FILE=%s", path)) begin
      $display("missing +FILE=");
      $finish;
    end
    if (!$value$plusargs("EXPECT=%d", expected)) expected = 0;
    if (!$value$plusargs("N=%d", n)) n = 0;
    if (!$value$plusargs("ALL=%d", all_mode)) all_mode = 0;
    if (!$value$plusargs("LABEL=%s", tag)) tag = "test";

    if (n <= 0) begin
      $display("missing or invalid +N=");
      $finish;
    end

    $readmemh(path, mem, 0, n - 1);

    repeat (2) @(posedge clk);
    @(negedge clk);
    rst = 0;

    for (i = 0; i < n; i = i + 1) begin
      @(negedge clk);
      valid = 1;
      code  = mem[i];
    end

    @(negedge clk);
    valid = 0;
    @(posedge clk);
    #1;

    $display("%0s: count=%0d expect=%0d", tag, all_mode ? count_all : count_qaf, expected);
    if ((all_mode ? count_all : count_qaf) !== expected) begin
      $display("FAIL");
      $fatal(1);
    end
    $display("PASS");
    $finish;
  end

endmodule

`default_nettype wire
