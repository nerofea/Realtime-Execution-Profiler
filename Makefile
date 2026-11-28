CXX ?= c++
CXXFLAGS ?= -std=c++17 -O2 -Wall -Wextra
.PHONY: build qnx test
build:
	mkdir -p build
	$(CXX) $(CXXFLAGS) modules/scheduler/latency.cpp -o build/latency -pthread
qnx:
	mkdir -p build
	q++ -Vgcc_ntox86_64 -std=c++17 -O2 modules/scheduler/latency.cpp -o build/latency-qnx
test:
	python3 -m unittest discover -s tests -v
