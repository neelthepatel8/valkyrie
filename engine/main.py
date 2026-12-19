class Board:
    white_pawns = 0
    white_knights = 0
    white_bishops = 0
    white_rooks = 0
    white_queens = 0
    white_kings = 0

    black_pawns = 0    
    black_knights = 0
    black_bishops = 0
    black_rooks = 0
    black_queens = 0
    black_kings = 0
    
    turn = 0
     
    def __init__(self):
        pass

def algebraic_to_index(alg: str): 
    assert len(alg) == 2
    file = ord(alg[0]) - 97
    rank = int(alg[1]) - 1
    return rank * 8 + file
    

def move(from_sq: str, to_sq: str): 
    from_index = algebraic_to_index(from_sq)
    to_index = algebraic_to_index(to_sq)
    print(from_index, to_index)

def main():
    move("a8", "h1")
    
if __name__ == "__main__":
    main()