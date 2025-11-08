# RISC-V Single-Stage Processor Simulator

This project is a Python-based simulator for a 32-bit single-stage RISC-V processor. It is designed to fetch, decode, and execute a subset of the RV32I instruction set from input files and produce detailed output reports on register state, memory state, and performance.

## 1. Implemented Architecture

The simulator models a classic **single-cycle processor**, where each instruction is fully executed in one clock cycle. The datapath is not pipelined, meaning the CPI (Cycles Per Instruction) is always 1.

The core components implemented are:
- **Instruction & Data Memory (`mem.py`)**: Separate memory modules to hold the program's instructions and data.
- **Register File (`core.py`)**: A 32-entry, 32-bit register file (`x0` is hardwired to zero).
- **ALU (`alu.py`)**: An Arithmetic Logic Unit that performs ADD, SUB, AND, OR, and XOR operations.
- **Instruction Decoder (`instruction.py`)**: Decodes the 32-bit machine code to determine the instruction type, registers, and immediate values.
- **Control Unit (`control.py`)**: Generates control signals based on the instruction's opcode.
- **Processor Core (`core.py`)**: The central `SingleCycleCore` class that wires all components together and executes instructions step-by-step.

### Supported Instructions
The simulator currently supports the following RV32I instruction types:
- **R-type**: `ADD`, `SUB`, `XOR`, `OR`, `AND`
- **I-type**: `ADDI`
- **Load-type**: `LW`
- **Store-type**: `SW`
- **Branch-type**: `BEQ`, `BNE`
- **Jump-type**: `JAL`
- **Halt**: A custom `HALT` instruction (`0xFFFFFFFF`) to terminate the simulation.

---

## 2. How to Run the Simulator

### Environment Setup
First, ensure you have the required Python packages installed.
```bash
pip install -r requirements.txt
```

### Basic Execution
To run the simulator on all test cases located in the default `./input/` directory, simply run `main.py`:
```bash
python main.py
```
This will generate output files in a directory named `./output_jk9286/`.

### Running a Specific Test Case
To run against a specific directory of input files, use the `--iodir` argument.
```bash
# Example: Run against a directory named 'my_tests'
python main.py --iodir=./my_tests/
```

### Debug Mode
Running with the `--debug` flag will save the output to a separate directory (`./output_jk9286_debug/`) to avoid overwriting standard results.
```bash
python main.py --debug
```

---

## 3. Understanding the Output

For each test case directory (e.g., `input/test1`), a corresponding output directory is created (e.g., `output_jk9286/test1/`). Inside, you will find the following files:

- **`SS_RFresult.txt`**: The state of all 32 registers after each clock cycle. This is useful for debugging the step-by-step execution of your program.

- **`DataMemObj_DMEMResult.txt`**: The final state of the entire data memory after the simulation has halted. Use this to verify that `SW` (store) instructions worked correctly.

- **`StateResult_SS.txt`**: A log of the processor's internal state after each cycle. It primarily shows the value of the Program Counter (`IF.PC`) and whether the processor is in a `nop` (halted) state. This is useful for tracing the control flow of the program.

- **`PerformanceMetrics.txt`**: A summary of the processor's performance.
    - **`#Cycles`**: Total clock cycles taken.
    - **`#Instructions`**: Total instructions executed.
    - **`CPI`**: Cycles Per Instruction (will be 1.0 for this single-stage core).
    - **`IPC`**: Instructions Per Cycle (will be 1.0 for this single-stage core).
