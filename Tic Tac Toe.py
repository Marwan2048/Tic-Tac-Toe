def actual_board(board_positions):
    print(board_positions[0],"|",board_positions[1],"|",board_positions[2])
    
    print("---------")
    
    print(board_positions[3],"|",board_positions[4],"|",board_positions[5])
    
    print("---------")
    
    print(board_positions[6],"|",board_positions[7],"|",board_positions[8])

def View_board(board):

    print(board[0],"|",board[1],"|",board[2])
    
    print("---------")
    
    print(board[3],"|",board[4],"|",board[5])
    
    print("---------")
    
    print(board[6],"|",board[7],"|",board[8])


def player_two_marker(player1_marker):
    if player1_marker=="X":
        player2_marker="O"
    else:
        player2_marker="X"
    return player2_marker

def Print_players_markers(player1_marker,player2_marker):
        print(f"Marker for player1 is: {player1_marker}")
        print(f"Marker for player2 is: {player2_marker}")
        print("-"*30)
        

def Check_tie(): #game finished
    x=len(postions_choosen)
    if x == 9:
        return "Full"  
    else:
        return "Not full"

def Check_win():
    if  board[0] == board[1] == board[2] and board[1] !=" " or \
        board[3] == board[4] == board[5] and board[4] !=" " or \
        board[6] == board[7] == board[8] and board[7] !=" " or \
        board[0] == board[3] == board[6] and board[3] !=" " or \
        board[1] == board[4] == board[7] and board[4] !=" " or \
        board[2] == board[5] == board[8] and board[5] !=" " or \
        board[0] == board[4] == board[8] and board[4] !=" " or \
        board[2] == board[4] == board[6] and board[4] !=" " :
        return "True"
        
    else:
        return "False"

postions_choosen=[]
board_positions=[" 1","2","3"," 4","5","6"," 7","8","9"]
board=[" "," "," "," "," "," "," "," "," "]

def main():
    actual_board(board_positions)
    
    player1_marker = input("Enter the marker for player1(X,O): ").upper()
    while player1_marker != "X" and player1_marker != "O":
        print("\nInvalid marker")
        player1_marker = input("Select(X,O)marker for player1: ").upper()  
    Print_players_markers(player1_marker,player_two_marker(player1_marker))
    
    
    for turn in range(1,11):
        if Check_win() == "False":
            if Check_tie() == "Not full":
                if turn % 2 != 0 :
                    player1_pos_choice =int(input("player1 choose marker's position(1,9): "))
                    if player1_pos_choice in postions_choosen :
                        while player1_pos_choice in postions_choosen:
                            print("The number was choosen before")
                            player1_pos_choice = int(input("Enter another position from(1:9) :"))
                        else:
                            postions_choosen.append(player1_pos_choice)
                            board[player1_pos_choice-1] = player1_marker
                            View_board(board)
                            Check_win()
                    else:
                        postions_choosen.append(player1_pos_choice)
                        board[player1_pos_choice-1] = player1_marker
                        View_board(board)
                        Check_win()
                    
                elif turn % 2 == 0 : 
                    player2_pos_choice =int(input("player2 choose marker's position(1,9): "))         
                    if player2_pos_choice in postions_choosen:
                        while player2_pos_choice in postions_choosen:
                            print("The number was choosen before")
                            player2_pos_choice = int(input("Enter another position from(1:9) :"))
                        else:
                            postions_choosen.append(player2_pos_choice)
                            board[player2_pos_choice-1] = player_two_marker(player1_marker) #player2 marker
                            View_board(board)
                            Check_win()
                            
                    else:
                        postions_choosen.append(player2_pos_choice)
                        board[player2_pos_choice-1] = player_two_marker(player1_marker) #player2 marker
                        View_board(board)
                        Check_win()        
                    print()              
            else:
                print("the game ended in a draw")
                break
        elif Check_win() == "True":
            if turn % 2 !=0:
                print("Player 2 Won !!!")
                break
            
            else:
                print("Player 1 Won !!!")
                break
main()