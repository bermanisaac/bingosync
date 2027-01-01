from generators_v2.bg2_ccomm_v1 import *
from generators_v2.board_analyzer import *
import os
import time
import multiprocessing

def gen_board(json: str, seed_start: int, count: int, gen_str: str, analyzers: list[BoardAnalyzer]):
    gen = CCommV1(json)

    for analyzer in analyzers:
        analyzer.__init__()

    for i in range(count):
        board = gen.default_generate(seed_start + i)

        for analyzer in analyzers:
            analyzer.analyze_board(board)

    for analyzer in analyzers:
        analyzer.write_board(seed_start, count, gen_str)


def multi_gen(json: str, thread_count: int, count_per: int, gen_str: str, analyzers: list[BoardAnalyzer]):
    processes : list[multiprocessing.Process] = []
    for i in range(thread_count):
        seed = count_per * i + 1
        process = multiprocessing.Process(target=gen_board, args=(json, seed, count_per, gen_str, analyzers))
        process.start()
        processes.append(process)


    for process in processes:
        process.join()

def run_boards_with_perf(json: str):
        start_time = time.perf_counter()
        multi_gen(json, thread_count, board_count, gen_str, analyzers)
        end_time = time.perf_counter()

        execution_time = end_time - start_time
        total_count = board_count * thread_count
        bps = total_count / execution_time

        print(f"Execution time for {total_count} boards: {execution_time:.6f} seconds")
        print(f"{(bps):.6f} boards per second")

        print("Merging output...")
        start_time = time.perf_counter()
        for analyzer in analyzers:
            analyzer.merge_output(thread_count, board_count, gen_str)
        end_time = time.perf_counter()
        print(f"Finished merging outputs in {(end_time - start_time):.2f} seconds")


json_path = "generators/generator_jsons_v2"
json_323 = os.path.join(json_path, "celeste_v2_lockout.json")
json_34 = os.path.join(json_path, "celeste_v2_3_4.json")

gen_str = "3_2_3"
board_count = 100_000
thread_count = 10

analyzers = [
    ResortSynergyCounter()
]

if __name__ == "__main__":
    with open(json_323, encoding="utf-8") as json_file:
        json = json_file.read().replace("\\n", "")

        run_boards_with_perf(json)

