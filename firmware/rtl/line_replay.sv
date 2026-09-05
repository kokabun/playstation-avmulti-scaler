// Original implementation: single-clock line replay primitive, not a full scaler.
module line_replay #(
    parameter integer WIDTH = 640
)(
    input wire clk, rst,
    input wire in_valid,
    input wire [23:0] in_rgb,
    output wire in_ready,
    input wire out_ready,
    output wire out_valid,
    output wire [23:0] out_rgb,
    output wire out_eol
);
    reg [23:0] mem [0:WIDTH-1];
    integer wr, rd;
    reg replay, second;
    assign in_ready = !rst && !replay;
    assign out_valid = !rst && replay;
    assign out_rgb = out_valid ? mem[rd] : 24'b0;
    assign out_eol = out_valid && rd == WIDTH-1;
    always @(posedge clk) begin
        if (rst) begin
            wr <= 0; rd <= 0; replay <= 0; second <= 0;
        end else if (!replay) begin
            if (in_valid) begin
                mem[wr] <= in_rgb;
                if (wr == WIDTH-1) begin
                    wr <= 0; rd <= 0; replay <= 1; second <= 0;
                end else wr <= wr + 1;
            end
        end else if (out_ready) begin
            if (rd == WIDTH-1) begin
                rd <= 0;
                if (second) begin replay <= 0; second <= 0; end
                else second <= 1;
            end else rd <= rd + 1;
        end
    end
endmodule
