from copy import deepcopy
from mem import DataMem, InsMem
from arg_utils import Args, get_args
from core import SingleStageCore


def execute_case(cfg: Args):
    instr_mem = InsMem("InstrMemObj", cfg.iodir)
    data_mem = DataMem("DataMemObj", cfg.iodir, cfg.output_dir)
    processor = SingleStageCore(cfg.output_dir, instr_mem, data_mem)

    while not processor.halted:
        processor.step()

    data_mem.outputDataMem()
    processor.myRF.outputRF(processor.cycle)
    processor.printState(processor.nextState, processor.cycle)
    processor.monitor.writePerformance(mode='w')


if __name__ == "__main__":
    params = get_args()
    print("🔧 Simulation starting... preparing environments\n")

    if not params.iodir.is_dir() or not any(params.iodir.iterdir()):
        print(f"Error: Input directory '{params.iodir}' not found or is empty.")
        exit(1)

    for case_path in params.iodir.glob("*"):
        if case_path.name.startswith("."):
            continue

        print(f"Executing scenario located at: {case_path}")
        case_args = deepcopy(params)
        case_args.iodir = case_path
        case_args.output_dir = params.output_dir / case_path.name
        case_args.output_dir.mkdir(parents=True, exist_ok=True)

        execute_case(case_args)
        print(f"Completed processing: {case_path.name}\n")

    print("All simulations have finished successfully!")
