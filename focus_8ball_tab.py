import subprocess

def focus_8ball_tab():
    script = r'''
    tell application "Google Chrome"
        activate
        repeat with w in windows
            repeat with i from 1 to (count of tabs of w)
                set t to tab i of w
                if URL of t contains "8ballpool.com" then
                    set active tab index of w to i
                    set index of w to 1
                    return
                end if
            end repeat
        end repeat
    end tell
    '''
    subprocess.run(["osascript", "-e", script])

if __name__ == "__main__":
    focus_8ball_tab()
