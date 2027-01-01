from generators_v2.bg2_ccomm_v1 import *
import os
from collections import defaultdict

class BoardAnalyzer:
    def __init__(self):
        self.data : defaultdict[int] = defaultdict(int)
        self.name = self.get_name()

    def get_name(self):
        return "board_analyzer"

    def analyze_board(self, board: GeneratorOutput):
        pass

    def write_board(self, seed_start: int, count: int, gen_str: str):
        with open(f"brute_forcer_out/{gen_str}_{self.name}_{seed_start}-{seed_start+count - 1}.txt", "w", encoding="utf-8") as file:
            for key, val in self.data.items():
                file.write(f"{key}:: {val}\n")

    def merge_output(self, thread_count: int, count_per: int, gen_str: str):
        self.data
        for i in range(thread_count):
            seed = count_per * i + 1
            file_path = f"brute_forcer_out/{gen_str}_{self.name}_{seed}-{seed+count_per - 1}.txt"
            with open(file_path, encoding="utf-8") as cts:
                lines = cts.readlines()
                for line in lines:
                    split = line.split("::")
                    terms = len(split)
                    key = split[0]
                    if key not in self.data:
                        self.data[key] = int(split[terms-1])
                    else:
                        self.data[key] += int(split[terms-1])
            os.remove(file_path)
        self.data = dict(sorted(self.data.items()))

        self.write_board(1, (thread_count * count_per), gen_str)

class ObjectiveCounts(BoardAnalyzer):
    def get_name(self):
        return "objective_counts"
    
    def analyze_board(self, board):
        for idx, obj in enumerate(board):
            self.data[f"{'%02d' % obj.tier}: {obj.name}"] += 1

class PairwiseObjectiveCounts(BoardAnalyzer):
    def get_name(self):
        return "pairwise_objective_counts"
    
    def analyze_board(self, board):
        for idx, obj in enumerate(board):
            for obj2 in board:
                self.data[(obj.name, obj2.name)] += 1

class PairwiseLineCounts(BoardAnalyzer):
    def get_name(self):
        return "pairwise_line_counts"
    
    def analyze_board(self, board):
        for idx, obj in enumerate(board):
            for obj2 in self.get_inline_squares(board):
                self.data[(obj.name, obj2.name)] += 1

    def get_inline_squares(board: GeneratorOutput, idx: int, size: int):
        row = idx % size

        row_start = idx - row
        row_elts = board[row_start:row_start+size]

        col_elts = board[row::size]

        return row_elts + col_elts

class ResortSynergyCounter(BoardAnalyzer):
    def get_name(self):
            return "resort_synergy_counts"
        
    def analyze_board(self, board):
        self.data[self.count_resort_synergy(board)] += 1


    resort_objs = [
        "Grabless Start of 3A",
        "Read the Letter in Huge Mess",
        "Get 5 Berries in PICO-8",
        "Reach Old Site in PICO-8",
        "Huge Mess: Chest ↓  Books ↑  Towel →",
        "Huge Mess: Towel →  Chest ↓  Books ↑",
        "Celestial Resort Blue Heart",
        "2 Winged Berries in 2 Chapters",
        "5 Winged Berries",
        "Talk to Theo in Elevator Shaft",
        "Grabless Huge Mess",
        "All Berries in Huge Mess (7)",
        "Huge Mess: Books ↑  Towel →  Chest ↓",
        "Huge Mess: Books ↑  Chest ↓  Towel →",
        "Grabless Elevator Shaft",
        "Celestial Resort Cassette",
        "Read the Diary in Elevator Shaft",
        "5 Keys",
        "All Berries in Presidential Suite (3)",
        "Grabless Presidential Suite",
        "All Berries in Start of 3A (11)",
        "All Berries in Elevator Shaft (4)",
        "Get 10 Berries in PICO-8",
        "Get the Orb in PICO-8",
        "15 Berries in 3A",
        "Stun Oshiro 10 Times",
        "Reach Library (3B Checkpoint)",
        "Complete PICO-8",
        "Get 15 Berries in PICO-8",
    ]
    def count_resort_synergy(self, board: GeneratorOutput) -> int:
        obj_count = 0
        for obj in board:
            if obj.name in self.resort_objs:
                obj_count += 1
        return obj_count