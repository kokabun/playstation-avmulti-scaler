module line_replay_tb;
    parameter integer W=8;
    reg clk=0, rst=1, iv=0, ready=0;
    reg [23:0] rgb=0;
    wire ir, ov, eol;
    wire [23:0] pixel;
    integer i, j, line;
    always #5 clk=~clk;
    line_replay #(.WIDTH(W)) dut(clk,rst,iv,rgb,ir,ready,ov,pixel,eol);
    initial begin
        #(1000 + W*300); $fatal(1,"watchdog");
    end
    initial begin
        repeat(2) @(negedge clk);
        rst=0; #1;
        for(line=0;line<3;line=line+1) begin
            for(i=0;i<W;i=i+1) begin
                if(!ir) $fatal(1,"input not ready");
                iv=1; rgb=line*256+i;
                @(negedge clk);
            end
            iv=0;
            for(j=0;j<2*W;j=j+1) begin
                ready=0;
                repeat(2) begin
                    if(!ov || pixel !== (line*256+j%W) || eol !== (j%W==W-1))
                        $fatal(1,"pixel/order/eol/stall mismatch");
                    @(negedge clk);
                end
                ready=1;
                @(negedge clk);
            end
            ready=0;
            if(ov || !ir || pixel !== 0) $fatal(1,"completion");
        end
        // Discard partial input on reset.
        iv=1; rgb=24'habcdef; @(negedge clk);
        rst=1; @(negedge clk);
        if(ov || ir || pixel !== 0) $fatal(1,"reset");
        rst=0; iv=0; @(negedge clk);
        if(!ir || ov) $fatal(1,"recovery");
        $display("PASS width=%0d: repeated lines, stalls, reset, blanking",W);
        $finish;
    end
endmodule
