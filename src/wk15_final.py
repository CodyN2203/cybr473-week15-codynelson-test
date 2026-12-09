'''
CYBR 473 - Final Project

Please follow the general assignment submission guidelines in Guidelines.md

---
Note:

All activities in this assignment must be performed exclusively within your own copy of Mooter
in the University of Arizona Cybersecurity Academy CyberHub (http://mooter.cybercore.lan).
Do not apply these techniques to any real platform, account, or individual without explicit written authorization.

---
Scenario:

ChirpyHub has released a new social network called Mooter. Posts on Mooter are called moots.

A list of Mooter usernames and password hashes leaked online. ChirpyHub's audit team found the list
and checked the accounts on it. Bots had hijacked a batch of them, so Trust and Safety suspended those accounts.

Suspended accounts are hidden from regular users. Only moderators can see them,
and you will not be given a moderator account.

The audit team provided you with two files:
    - assets/mooter_accounts.csv - the leaked list of usernames and password hashes.
      It mixes live Mooter accounts with the suspended ones.
    - assets/suspended_moots.csv - a moderation export of the moots the suspended accounts posted.

You are performing an approved web scrape and penetration test of Mooter for ChirpyHub.

To successfully complete this assignment, you must follow the steps in the task section.

---
Environment:

- Mooter only runs inside your lab. Open your Kali workstation in CyberHub and use http://mooter.cybercore.lan
  (http, not https). It will not load from your own laptop.
- Your Mooter is your own copy. Every copy starts with the same accounts and the same public feed,
  but nobody else can see the moots or accounts you create, and you can't see theirs.
- PyCharm is installed on Kali. Clone your repository there and run your scripts on Kali.
- Mooter pages require a login. Make your own account with Sign up
    - META DETAILS: Mooter was designed with some intentional vulnerabilities so never use a real password for these types of lab assignments.
- Never shut down or restart the Kali workstation. Close the console or browser tab instead.
    - If you shut it down you'll need to open a support ticket.
- Record your videos with your own computer's screen recorder while the Kali console is on screen.

---
Task:

- Carefully review the artifacts from the data leaks in the examples folder.
- Carefully review the assets in the assets folder.
- Carefully review the shared articles in D2L for the Final.
- Review your past assignments for a refresher
- Create multiple scripts in the src/ folder as listed below

##############################################################################
Part 1 - Web/Moot Scraper               (moot_scraper.py)
##############################################################################

Write a script that:

    Uses Selenium to:
     - Log in to Mooter with your own account (http://mooter.cybercore.lan/login)
     - Scrape moots in the public feed (http://mooter.cybercore.lan/public)
        - The feed loads more moots as you scroll, so your script will need to scroll.
        - Skip the "Promoted" ads. They are not moots.
     - Use a regular expression to skip moots that contain only urls and/or hashtags.

        For Example:

         - if the moot looks like any of these, skip it:
           - "https://www.cnn.com/weather/live-news/winter-storm-bomb-cylone-climate"
           - "https://www.cnn.com/weather/live-news/winter-storm-bomb-cylone-climate #news"
           - "#iamsobored"

           but do keep moots like:
           - "The weather is crazy today! #Arizona" etc.
        - You should have at least 50 moots that meet our criteria.

    - Export these moots to a CSV in the docs/ folder - call it raw_moots.csv
    - The CSV must have these columns filled out
         User | Content

##############################################################################
Part 2 - Overall Moot Sentiment Analysis  (moot_sentiment_analysis.py)
##############################################################################

Write a script that:

    - Uses the Natural Language Tools (Transformers) we've reviewed in class:
    - Reads raw_moots.csv AND assets/suspended_moots.csv
        - The two files don't use the same column names. Your script has to merge them.
        - Categorizes each moot as "Neutral" "Negative" or "Positive"
            (Hint: You may need to find a model that does 3,
             perhaps: cardiffnlp/twitter-roberta-base-sentiment)
        - Use the examples in the previous assignments to assist you and as a base

    - Calculate if the sentiment is overall more positive, negative, or neutral, twice:
        - Public: only the moots from the public feed (what any user can see)
        - Overall: every moot, including the suspended accounts

    - Export these to analysed_moots.csv with the columns
        User | Content | Sentiment | Source        (Source is "Public" or "Suspended")

##############################################################################
Part 3 -  Targeted Moot Scraping  (targeted_scraping.py)
##############################################################################

- The usernames and password hashes the audit team found are in

  assets/mooter_accounts.csv

Write a script that:

- Checks every account in assets/mooter_accounts.csv against the live site
    - Using Selenium:
        - Go to each person's profile - note the url is http://mooter.cybercore.lan/<username_here>
        - If the profile exists, scrape all the moots on the profile (scroll until there are no more).
        - If the profile is not found, the account is suspended (hidden from regular users).
          Record it as suspended and move on.
          Your script must not crash on these.
        - Export the live moots to one main csv (targeted_moots.csv) with the following columns:
            Poster | Content
        - Export the account status to account_status.csv with the following columns:
            Username | Status        (Status is "Live" or "Suspended")

Capture Scraping at Least One Account on Video and Submit in docs/ or in D2L.

##############################################################################
Part 4 -  Targeted Profiling  (targeted_profiling.py)
##############################################################################

Write a script that:

- Creates a profile data structure for every account in assets/mooter_accounts.csv
    - Live accounts: use the moots you scraped in targeted_scraping.py
    - Suspended accounts: use their moots in assets/suspended_moots.csv
- See assets/fluffysdad.json for an example of what this may look like.

To accomplish this:
    - Use tools at your disposal
        - This includes NLTK, SciKit, Regular Expressions, String Manipulation, etc. to write a script to generate potential password candidates.
        - Do not deviate to packages we didn't discuss in class - if you do be prepared to explain them in detail and a potential loss of points.
        - You will have to use your creativity here.

        - My recommendation is:
            - First read the moots yourself
            - Notice keywords such as "fluffy" or "titanic"
            - See which stand out to you.
            - See which numbers stand out, birthdays, ages, favorite numbers.
            - See which symbols stand out "!" "@" etc.
            - Then try to extract these same keywords/numbers/ symbols using your python script
                - This part does not need to be perfect, but you must use at least one of the tools we covered in class
                - Hint: Remember when we labeled parts of speech like nouns? Could this be useful here?

        - Once your script gathers some key information:
            - Use your favorite data structure to keep tabs of each account and create a profile for them.
            - My recommendation is to use a json (remember we used json before in our API assignments) with keywords and numbers like
                {"joe": { "keywords" : ["fluffy", "dog", "cyber", "titanic", "love"], "key_numbers" : [20, 41, 33, 22, 24] }, "key_symbols: "!"}
                - Or perhaps a csv for each person. If you are more comfortable with CSVs.

        - Export the profiles

            - Screenshot the entire raw profile you created for one person and save it in docs/

        - Manually add additional data that may have been too difficult/time-consuming to scrape with your script/process.
            - For example:
                - Maybe a moot mentions a dog but never says the breed in a way your script picks up,
                  so you manually add keywords like "chihuahua" etc. to your profile
                - Maybe you can deduce a birthday or key date/number from the moots that your script couldn't easily identify

                - Add "comments" in your data about these manual entries
                 See the fluffysdad.json for an example of how this should be done.

        - The minimum requirement is that you add at least two (2) manual edits to one (1) profile.
            - Feel free to add more if you wish.

        - There is already a JSON for @fluffysdad in the assets folder from a data profile the cybersecurity team built before.
            - Use this to help guide you when building other data profiles.

        - Whatever data structure you use make sure you submit these profiles in docs/profiles.
        - If you manually add keywords make sure it is indicated in the comments.
        - Look at the fluffysdad.json to see a sample profile you can use when building yours.

            - Screenshot the same profile you saved above but with your manual edits and save it in docs/

##############################################################################
Part 5 -  Targeted Password Cracking  (targeted_cracking.py)
##############################################################################

Write a script that:

    - Cracks the password hashes in assets/mooter_accounts.csv in two passes.

    - In the password cracking assignment you attempted to crack passwords by using the password hashing functions that leaked.
    - You will do the same here. The hashing code is in examples/previous/cracking/password_hasher.py

    - Pass 1 - Wordlist attack:
        - Try a list of common passwords against every hash first.
        - Start with examples/previous/cracking/common_passwords.py, then add the first 200 lines of
          ONE of these wordlists (your choice):
            - rockyou, which ships with Kali: /usr/share/wordlists/rockyou.txt.gz
              (it is compressed; you can read it with Python's gzip module)
            - SecLists 10k-most-common.txt, the GitHub list from the Week 12 resources:
              https://raw.githubusercontent.com/danielmiessler/SecLists/master/Passwords/Common-Credentials/10k-most-common.txt
        - Mention in your reflection which wordlist you used.
        - Weak passwords fall here. Some accounts in the leak are still using them.

    - Pass 2 - Profile attack:
        - Use the profiles you created in docs/profiles to guess the passwords the wordlist missed.
        - The most important thing to consider here is that you make the best attempt
          to try to "guess" the password.

        Some potential approaches:
            - try to combine the keywords with numbers, symbols, with each other -> so Fluffy20! or FluffyFluffy20 or FluffyDog or Fluffy2020 etc..
            - play with different cases (password, Password, PassWord)
            - swap letters for symbols like elite -> 3li73, arizona -> @riz0n@ etc.

        - For full points: do at least 5 string transformations, combination attempts.

    - NOTE: To get full points you are not expected to crack any passwords other than @anthonysmith's and @fluffysdad's,
      so do not be discouraged.
        - @anthonysmith should fall to the wordlist.
        - Considering @fluffysdad's profile, this one may have a little more data to work on to help you solve it...
        - If you followed some of the potential approaches above you will certainly find it.

    - EXTRA CREDIT: You will get +1 point extra credit for every suspended classmate's password you crack that is not your own.
        - The suspended accounts are the Mooter accounts you and your classmates created in the Week 12 assignment.
          Their hashes were on the leaked list, and that is how the bots got in.
        - Your own account is in there too. Use it to test your script, since you already know the answer.

    - Export all cracked passwords to docs/cracked_passwords.csv with the columns
        Username | Password | Method        (Method is "Wordlist" or "Profile")
    (We don't commit raw passwords to GitHub so make sure it's submitted in D2L Only!)

##############################################################################
Part 6 -  Account Automation (account_control.py)
##############################################################################

Write a script that:

    - Uses Selenium to:
        - Log in to anthonysmith's account
        - Post a moot with your favorite part of this course.

    - Suspended accounts are locked, so they can't log in. Only live accounts work here.
    - If you tried everything and could not obtain anthonysmith's password, use Selenium to log in to your own Mooter account.

Capture This on Video and Submit in docs/ or in D2L.

##############################################################################
Part 7 -  Reflection.md
##############################################################################

Add a reflection.md file in the docs/ folder that addresses the following:

    - Could you scrape Mooter with BeautifulSoup instead of Selenium? Why or why not?
      (Hint: look at what your browser actually requests when the feed loads more moots.)

    - Why did we use Transformers for sentiment analysis as opposed to another NLP tool?

    - Why would a security team care about sentiment in a platform's public feed?
    - What real-world impacts could public sentiment data have?
    - Was Mooter's public sentiment positive, negative, or neutral?
    - Did the overall sentiment change once you included the suspended accounts? Why might that be?

    - Were you able to crack all the passwords? Why or why not?
    - Reflect on what made some passwords easier or harder to crack.
    - These accounts were hijacked after their hashes leaked. How did a leaked hash turn into a hijacked account,
      and what should ChirpyHub do to stop it from happening again?

    - How is the data in your final CSVs/JSONs useful to the ChirpyHub security team?
    - What challenges did you encounter during the assignment?

##############################################################################
Part 8 -  Reflection Video
##############################################################################

Submit a narrated video (2-3 minute video) where you:
 - Walk through your overall process from start to finish.

##############################################################################
Part 9 -  Executive Presentation Deck to ChirpyHub CSO
##############################################################################

Review ChirpyHub's Issues as we've encountered throughout the course in
previous scripting assignments

In nearly every assignment, we addressed a security issue ChirpyHub had.

Submit an executive deck (executive_deck.pdf) and presentation (2-5 minute video) where you:

 - Provide 3-4 Strong Security Recommendation to the ChirpyHub CSO.
 - Explain the role Python Scripts have to harden the security posture of ChirpyHub and Mooter.
 - Showcase one of your past scripts (with screenshots or live demo) and demonstrate the value.
    - The script should be one that features a technology or concept not covered in the final project.
    - For example, the steganography project.
 - Your executive deck should be visually compelling.

##############################################################################
Approved AI Usage for this Assignment
##############################################################################

Since you are presenting to the CSO of ChirpyHub, you are expected to have professional and neat results.

To assist you in this process you may use AI to do the following:

- Clean up your executive deck
    - If you do this, also submit your RAW unedited deck (docs/executive_deck_raw.pdf)
- Check your reflection for typos and formatting.
    - If you do this, also submit your RAW unedited reflection (docs/reflection_raw.md)
- Explore interesting data from moots that you may not have noticed yourself.
    - Your prompt should show the numbers/JSON fields you already identified
    - If you do this, submit your prompts and responses

Disclose all AI usage in docs/ai_usage.md: which tool, what you used it for, and your prompts and responses.
ALL AI USAGE MUST BE DISCLOSED OR YOU RISK GETTING A ZERO ON THE FINAL.

As always, you may NOT use any tool to write code for you.

You are allowed to reference previous course material.
You may copy, paste, and adjust past examples and submissions.
If there is a part you are stuck on, there is a discussion post in the D2L Site you can use to ask your peers.
You may also attend your instructor's office hours or email questions directly.

---

Submit:

1) Your Python scripts (in src/)
   - moot_scraper.py
   - moot_sentiment_analysis.py
   - targeted_scraping.py
   - targeted_profiling.py
   - targeted_cracking.py
   - account_control.py

2) Docs folder (docs/) containing:
   - raw_moots.csv
   - analysed_moots.csv
   - targeted_moots.csv
   - account_status.csv
   - profiles/ (folder containing all user profile JSON files)
   - reflection.md
   - Screenshot of one complete raw profile
   - Screenshot of the same profile but with your manual edits
   - executive_deck.pdf
   - If you used AI (see Approved AI Usage above):
       - ai_usage.md
       - executive_deck_raw.pdf and/or reflection_raw.md

We don't commit raw passwords to GitHub so make sure it's submitted in D2L Only:
    - cracked_passwords.csv


3) Four Videos (submit in docs/ or D2L):
   - Video 1: Scraping at least one Mooter account using Selenium - (Moot_Scraper.mp4)
   - Video 2: Logging in to @anthonysmith's account and posting a moot - (Login.mp4)
     (or your own account if password was not cracked)
   - Video 3: Process Walkthrough - (Reflection.mp4)
   - Video 4: Executive Presentation - (Presentation.mp4)
   - Must be .mp4 or .mov. Do not use YouTube or any other outside service.

'''
