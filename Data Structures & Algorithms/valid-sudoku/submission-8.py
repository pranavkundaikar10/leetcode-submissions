class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rset, cset, bset = defaultdict(set), defaultdict(set), defaultdict(set)
        rows, cols = len(board), len(board[0])

        for r in range(rows):
            for c in range(cols):
                value = board[r][c]
                if value == ".":
                    continue
                
                if value in rset[r] or value in cset[c] or value in bset[(r//3, c//3)]:
                    return False
                
                rset[r].add(value)
                cset[c].add(value)
                bset[(r//3, c//3)].add(value)
        
        return True



