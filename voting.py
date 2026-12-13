import csv
class VotingSystem:
    def __init__(self) -> None:
        self._candidates = {
            1: "Phineas",
            2: "Baljeet",
            3: "Buford",
        }
        self._votes = {
            "Phineas": 0,
            "Baljeet": 0,
            "Buford": 0,
        }
        self.load_votes()
    def cast_vote(self, candidate_id: int) -> str:
        if candidate_id not in self._candidates:
            raise ValueError("Invalid candidate. Choose 1, 2, or 3.")
        candidate = self._candidates[candidate_id]
        try:
            with open("votes.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([candidate])
            self._votes[candidate] += 1
        except Exception as error:
            raise Exception("Unable to save vote.") from error
        return candidate
    def load_votes(self) -> None:
        try:
            with open("votes.csv", "r", newline="") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row and row[0] in self._votes:
                        self._votes[row[0]] += 1
        except FileNotFoundError:
            pass
    def get_results(self) -> dict[str, int]:
        return self._votes.copy()
    def get_total(self) -> int:
        return sum(self._votes.values())