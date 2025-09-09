import curses

from curses import wrapper

def main(stdscr):
    stdscr.clear()
    stdscr.keypad(True)
    curses.curs_set(0)

    rows, cols = stdscr.getmaxyx()
    y  = rows//2
    x = cols//2

    stdscr.addstr(0,0,"Arrow Key Movement - Press 'q' to Quit")
    stdscr.addstr(y,x,"@")
    stdscr.refresh()
    
    while True:
        
        key = stdscr.getch()
        stdscr.addstr(y,x," ")

        if key == ord("q") or key == ord("Q"):
            break
        elif key == curses.KEY_UP and y>1:
            y -= 1
        elif key == curses.KEY_DOWN and y < rows-1:
            y += 1
        elif key == curses.KEY_LEFT and x > 0:
            x -= 1
        elif key == curses.KEY_RIGHT and x <cols-1:
            x += 1

        stdscr.addstr(y,x,'@')
        stdscr.refresh()
wrapper(main)
