Personal Diary - Simple Python Script
-------------------------------------
A super-simple personal diary in Python that stores special events and tells you if today is a happy or special day.
No extra packages needed — works with just Python installed.

Features :

i) special events (e.g., birthdays, anniversaries, celebrations)

ii)Checks if today matches any special event

iii)Shows a message in the terminal

iv)Saves events to a JSON file for easy editing

How it works :

1)Add your events directly in the script (personal_diary.py) inside the events list.

2)The first time you run the script, it creates an events.json file to store your events.

3)Every time you run it:

It checks today's date.

4)If today matches an event, it prints a celebration message.

Otherwise, it says there’s nothing special today.

File Structure :

personal_diary.py    # Main script
events.json          # Event data file (auto-created on first run)

Requirements :

Python 3.x
(No other packages or installations required)

 Usage:

Clone this repository

git clone https://github.com/yourusername/personal-diary.git
cd personal-diary

2.Run the Script 

python personal_diary.py


3.Edit your events 

You can:

a)Change the events list inside personal_diary.py

Or edit events.json directly in this format:

[
    {"title": "Mom's Birthday", "date": "2025-08-15"},
    {"title": "Anniversary", "date": "2025-08-20"}
]


Example Output:

If today is 2025-08-15:
🎉 Special events today!
- Mom's Birthday (Today!)


If there’s nothing special today:
No special events today.







