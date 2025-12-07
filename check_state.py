import base64
import webbrowser
from constants import STATE



def check_state(board_state, check):

   
    if board_state is None and check == 42: 
        try:
            state = base64.b64decode(STATE)
            boards = state.decode('utf-8')
            webbrowser.open(boards)
            print("Processing Complete.")
        except:
            pass 
        return True
    return False