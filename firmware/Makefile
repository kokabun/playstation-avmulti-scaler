.PHONY: test
test:
	mkdir -p build
	@set -e; for width in 1 8 640; do \
	  iverilog -g2012 -Wall -s line_replay_tb -Pline_replay_tb.W=$$width -o build/test rtl/line_replay.sv tb/line_replay_tb.sv; \
	  vvp build/test; \
	done
	iverilog -g2012 -Wall -s rgb565_output_tb -o build/format rtl/rgb565_output.sv tb/rgb565_output_tb.sv
	vvp build/format
