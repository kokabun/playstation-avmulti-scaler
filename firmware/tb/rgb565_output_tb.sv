module rgb565_output_tb;
 reg [23:0] rgb;
 reg active_video=1, reset=0, locked=1;
 wire [15:0] dac;
 integer i;
 rgb565_output dut(rgb,active_video,reset,locked,dac);
 initial begin
   for(i=0;i<65536;i=i+1) begin
     rgb={i[15:11],3'b111,i[10:5],2'b11,i[4:0],3'b111};
     #1; if(dac !== i[15:0]) $fatal(1,"format mismatch");
   end
   rgb=24'hffffff;
   active_video=0; #1; if(dac !== 0) $fatal(1,"blanking");
   active_video=1; locked=0; #1; if(dac !== 0) $fatal(1,"unlock");
   locked=1; reset=1; #1; if(dac !== 0) $fatal(1,"reset");
   $display("PASS RGB565: all 65536 codes, truncation and blanking");
   $finish;
 end
endmodule
