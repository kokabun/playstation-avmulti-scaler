// Original combinational formatter. D15..11=R, D10..5=G, D4..0=B.
// Hardware translation and safe power sequencing are outside this module.
module rgb565_output(
 input wire [23:0] rgb888,
 input wire active_video, reset, signal_locked,
 output wire [15:0] dac
);
 assign dac = (!reset && signal_locked && active_video)
            ? {rgb888[23:19],rgb888[15:10],rgb888[7:3]} : 16'h0000;
endmodule
