# Wonder Kidz Studio - week 6 (Mon 7 Dec - Sun 13 Dec 2026). Advent days 7-13.
# Week-5 review (6 Dec): voiceover lifted TikTok views ~35%; countdown "draw / finish it" pages and Advent posts won likes;
# tracing + spot-the-difference won YouTube/Instagram; plain puzzles (sudoku, maze, odd one out) weakest; Instagram skip
# rate 80-100%. Changes approved by Charlize:
#  - page visible in the first second (lighter top gradient, g_pow), more draw/finish + tracing + spot-difference,
#  - fewer plain puzzles, "find star #N" countdown story pages, last-minute printable gift angle from Thu 10 Dec,
#  - Instagram first comment with a question/answer to start comments; carousel videos on TikTok only.
# Pages 30/51/55 (Activity Book) were only one slide inside a silent week-3 photo carousel, never a post of their own.
# Facts only from the books / store page (text checked against the PDFs and site_src/products.json).
SITE = "https://wonderkidzstudio.pages.dev"
SHORT = "https://tinyurl.com/wonderkidz01"
CD_LINK = SITE + "/cozy-christmas-countdown/"
BUNDLE_LINK = SITE + "/ultimate-christmas-activity-bundle/"
FREE = "Get 34 Christmas printables free."
CTA_A = "Grab thirty-four free Christmas printables. Link in bio!"
CTA_D = "It's from our Cozy Christmas Countdown. Link in bio!"
CTA_G = "It's a printable. Download it tonight. Link in bio!"
CTA_B = "Three books in one printable bundle. Link in bio!"

A = dict(kind="A", book="activity", inside_title="What kids practise", page_title="From our activity pages",
         page_extra="+ 34 free printables (link in bio)", more_title="34 free printables",
         s4_sub=["Mazes, I Spy, coloring & more", "Free PDF · print at home"], pin_cta="Get free printables",
         pin_link=SITE + "/", swipe_text="swipe to try it", page_cut=1500)
D = dict(kind="A", book="countdown", inside_title="Why kids love it", page_title="Cozy Christmas Countdown",
         page_extra="25 days of Advent fun", more_title="25 days like this",
         s4_sub=["A story, an activity & a kindness", "mission for every day"], pin_cta="See the countdown",
         pin_link=CD_LINK, swipe_text="swipe to see the page", page_cut=1500,
         facts="ages 4–8 · Dec 1st to 25th")
G = dict(D, inside_title="A last-minute gift", page_extra="Printable · instant download", more_title="Print it tonight",
         s4_sub=["25 days of stories, crafts", "and kindness missions"], pin_cta="Get the countdown")
ATAGS = ["#christmasactivities", "#kidsactivities"]
DTAGS = ["#adventcalendar", "#christmascountdown", "#adventforkids", "#christmasactivities"]
GTAGS = ["#lastminutegifts", "#christmasprintables", "#adventforkids", "#christmasactivities"]
D_IG = "\n\nFrom our Cozy Christmas Countdown: every day from December 1st to 25th has a short story, a picture to color, an activity and a Kindness Mission.\nLink in bio."
G_IG = "\n\nThe Cozy Christmas Countdown is a printable Advent activity calendar for kids ages 4–8: a Christmas story, coloring page and craft for every day from December 1st to 25th, plus daily kindness missions, a star tracker and a paper chain countdown. Instant download.\nLink in bio."


def act(key, p, num, ht, tag, hook, sub, layers, facts, tt, igb, extra_tags, yt, ytd, pt, pd, vo, pin_title, pin_sub, fc, pad=None):
    d = dict(A, key=key, pdf_page=p, num=num, hook_type=ht, tag=tag, hook=hook, sub=sub, layers=layers, facts=facts,
             tt=tt, ig=f"{hook}\n\n{igb}\n\n34 free Christmas printables: link in bio.", tags=extra_tags + ATAGS,
             yt=yt, ytd=ytd, pt=pt, pd=pd + " " + FREE, vo=vo + [CTA_A], pin_title=pin_title, pin_sub=pin_sub, ig_first=fc)
    if pad: d["pad"] = pad
    return d


def cd(key, p, ht, tag, hook, sub, layers, tt, igb, yt, ytd, pt, pd, vo, pin_title, pin_sub, fc, pad=None):
    d = dict(D, key=key, pdf_page=p, num=p, hook_type=ht, tag=tag, hook=hook, sub=sub, layers=layers,
             tt=tt + " Link in bio.", ig=f"{hook}\n\n{igb}" + D_IG, tags=DTAGS,
             yt=yt, ytd=ytd, pt=pt, pd=pd, vo=vo + [CTA_D], pin_title=pin_title, pin_sub=pin_sub, ig_first=fc)
    if pad: d["pad"] = pad
    return d


def gift(key, p, tag, hook, sub, layers, tt, igb, yt, ytd, pt, pd, vo, pin_title, pin_sub, fc, pad=None):
    d = dict(G, key=key, pdf_page=p, num=p, hook_type="gift", tag=tag, hook=hook, sub=sub, layers=layers,
             tt=tt + " Printable, link in bio.", ig=f"{hook}\n\n{igb}" + G_IG, tags=GTAGS,
             yt=yt, ytd=ytd, pt=pt, pd=pd, vo=vo + [CTA_G], pin_title=pin_title, pin_sub=pin_sub, ig_first=fc)
    if pad: d["pad"] = pad
    return d


def star(key, p, n, title, find, said, story, mission, vo2):
    """A countdown story page: find golden star #n in the picture."""
    hook = said.replace(f"number {n}", f"#{n}")
    return cd(key, p, "star", f"DAY {n} · FIND STAR #{n}", hook, f"Day {n}: {title}",
              ["A story to read aloud", f"Find golden star #{n}", "A picture to color", "A Kindness Mission"],
              f"{hook} 🌟 Day {n} of our Cozy Christmas Countdown: {title}. Comment when you find it!",
              f"{story}\n\nKindness Mission: {mission}\n\nComment when your kid finds the star 👇",
              f"Advent Day {n}: {title} #shorts"[:60],
              f"Day {n} of the Cozy Christmas Countdown: {title}. Can you find star number {n}?",
              f"Advent Day {n}: {title} – Christmas Story for Kids",
              f"Day {n} of the Cozy Christmas Countdown, a 25-day Advent activity book for kids ages 4–8: {title}. {find} A Kindness Mission for every day.",
              [said, vo2], f"Advent Day {n}: {title}", "Find the golden star",
              f"Did your kid find star #{n}? 🌟 Tell us where it was hiding 👇")


ITEMS = [
 # ---------- Mon 7 Dec
 act("trace_tree_star_gift", 51, 45, "skill", "TRACE & WRITE", "Can your kid write TREE, STAR and GIFT?",
     "trace first, then write", ["Letter shapes", "Pencil control", "First Christmas words", "Say each word out loud!"], "just a pencil",
     "Can your kid write TREE, STAR and GIFT? ✏️ Trace first, then write on their own!",
     "Trace each Christmas word, then try writing it on your own. Practise your pencil skills for the Christmas Fair!",
     ["#handwritingpractice", "#preschoolactivities"], "Trace and Write: TREE, STAR, GIFT #shorts",
     "A Christmas trace-and-write page: TREE, STAR and GIFT.", "Christmas Trace and Write: TREE, STAR, GIFT (Printable)",
     "A Christmas handwriting page for preschool and kindergarten: trace and write TREE, STAR and GIFT. Builds letter formation and pencil control.",
     ["Can your kid write tree, star and gift?", "Trace each word first, then try it on your own!"],
     "Trace and Write: TREE · STAR · GIFT", "Christmas handwriting practice",
     "Which word did your kid write best: TREE, STAR or GIFT? ✏️👇", pad=True),
 cd("star_picture", 32, "create", "DAY 13 ACTIVITY", "Can your kid invent a brand-new star picture?", "dots + lines = a new shape",
    ["Draw dots in the sky", "Join them with lines", "Name your shape", "Like Pip's cookie star!"],
    "Can your kid invent a brand-new star picture? ✨ Draw dots, join them with lines, and name the shape!",
    "Draw dots in the sky box, then join them with lines to make your own shape. What did you make? Pip saw a star shaped like a cookie. Waddles saw one shaped like a sled!\n\nComment what your kid's star picture is 👇",
    "Make Your Own Star Picture! Christmas Activity #shorts",
    "Day 13 of the Cozy Christmas Countdown: make your own star picture.",
    "Make Your Own Star Picture: Christmas Drawing Activity for Kids",
    "A Christmas drawing activity from the Cozy Christmas Countdown: draw dots in the night sky, join them with lines and name your own star picture.",
    ["Can your kid invent a brand-new star picture?", "Draw some dots, join them up, and give it a name!"],
    "Make Your Own Star Picture", "A Christmas drawing activity",
    "Pip saw a cookie, Waddles saw a sled. What did your kid's star picture make? ✨👇"),
 star("day8_trim_tree", 21, 8, "Trim the Tree", "Star number eight is waiting at the very top of the tree.",
      "Can your kid spot golden star number 8?",
      "It was tree day! Juniper hung round, shiny ornaments, one by one. Waddles climbed on Pip's shoulders to reach the top branch.",
      "Help decorate or tidy one spot of your home to make it cozy.",
      "It's tree day in Snuggle Woods. Look at the very top!"),
 # ---------- Tue 8 Dec
 act("spot_diff_fair", 30, 24, "challenge", "SPOT 5 DIFFERENCES", "Can your kid spot all 5 differences?",
     "the Christmas Fair is almost ready", ["Looking closely", "Focus", "Comparing pictures", "Time them!"], "pencil + a sharp eye",
     "Can your kid spot all 5 differences? 🔍 The Christmas Fair is almost ready. Comment how fast they found them!",
     "The Christmas Fair is almost ready. Look closely and circle 5 things that are different in the bottom picture.\n\nComment how fast they found them 👇",
     ["#spotthedifference", "#brainteasersforkids"], "Spot 5 Differences: The Christmas Fair #shorts",
     "A Christmas spot-the-difference page: circle 5 differences.", "Spot Five Differences: Christmas Fair Puzzle for Kids",
     "A Christmas spot-the-difference page for kids: the Christmas Fair is almost ready. Circle 5 things that are different in the bottom picture.",
     ["Can your kid spot all five differences?", "The Christmas Fair is almost ready. Look closely!"],
     "Spot 5 Differences: The Christmas Fair", "A Christmas puzzle for kids",
     "How long did it take your kid to find all 5? ⏱️ Drop the time 👇"),
 cd("clap_pattern", 40, "game", "DAY 17 ACTIVITY", "Can your kid clap this pattern?", "clap, clap, pat, pat…",
    ["Clap your hands", "Pat your knees", "Follow each row", "Then make your own!"],
    "Can your kid clap this pattern? 👏 CLAP = clap your hands, PAT = pat your knees. Then make up your own!",
    "Follow each row from left to right: CLAP = clap your hands, PAT = pat your knees. Then make up your own pattern in the last row! It's the Day 17 activity, after Pip, Juniper and Waddles make music.\n\nShare your kid's own pattern 👇",
    "Clap the Pattern! A Christmas Rhythm Game #shorts",
    "Day 17 of the Cozy Christmas Countdown: clap the pattern.",
    "Clap the Pattern: Christmas Rhythm Game for Kids",
    "A Christmas music game from the Cozy Christmas Countdown: clap your hands and pat your knees to follow each row, then make up your own pattern.",
    ["Can your kid clap this pattern?", "Clap your hands, pat your knees, and make up your own!"],
    "Clap the Pattern: Christmas Rhythm Game", "A screen-free music game",
    "Write your kid's own pattern here, and we'll try it! 👏 (CLAP / PAT) 👇"),
 star("day9_snowman", 23, 9, "Snowman Builders", "The snowman's top button wasn't a button at all.",
      "Where is golden star number 9 hiding?",
      "\"Roll, roll, roll!\" The friends built a snowman as tall as Pip. Waddles gave it a carrot nose. Juniper gave it a hat. Pip gave it his striped scarf. Well, just for a minute.",
      "Help a grown-up with a chore outside or inside today.",
      "Look closely at the snowman's buttons!"),
 # ---------- Wed 9 Dec
 act("trace_numbers", 55, 49, "skill", "COUNT & WRITE 1–10", "Can your kid trace 1 to 10?",
     "count, then trace", ["Counting to 10", "Number shapes", "Pencil control", "Say each number out loud!"], "just a pencil",
     "Can your kid trace the numbers 1 to 10? ✏️ Count, trace and say each number out loud!",
     "Count and write: trace the numbers 1 to 10. Practise your pencil skills for the Christmas Fair!",
     ["#numbertracing", "#preschoolactivities"], "Trace the Numbers 1 to 10! Christmas Counting #shorts",
     "A Christmas count-and-write page: trace the numbers 1 to 10.", "Christmas Number Tracing 1–10 for Preschool (Printable)",
     "A Christmas count-and-write page for preschool: trace the numbers 1 to 10. Builds counting and pencil control.",
     ["Can your kid trace the numbers one to ten?", "Count them, trace them, and say each one out loud!"],
     "Trace the Numbers 1 to 10", "Christmas counting practice",
     "Which number is the trickiest for your kid to write? 🔢👇", pad=True),
 cd("decorate_cookies", 50, "create", "DAY 22 ACTIVITY", "How would your kid decorate these cookies?", "icing, sprinkles and faces",
    ["A star, a tree, a gingerbread", "A bell, a heart, a circle", "Icing, sprinkles & faces", "Bake real ones too!"],
    "How would your kid decorate these cookies? 🍪 Icing, sprinkles and faces on every one!",
    "Add icing, sprinkles and faces to every cookie! Bake real cookies with a grown-up if you can. It's the Day 22 activity: Cookie Day in Snuggle Woods.\n\nShare your kid's cookie designs 👇",
    "Decorate the Christmas Cookies! Drawing for Kids #shorts",
    "Day 22 of the Cozy Christmas Countdown: decorate the cookies.",
    "Decorate the Christmas Cookies: Drawing Activity for Kids",
    "A Christmas drawing activity from the Cozy Christmas Countdown: add icing, sprinkles and faces to a tray of star, tree, gingerbread, bell and heart cookies.",
    ["How would your kid decorate these cookies?", "Icing, sprinkles, and a happy face on every one!"],
    "Decorate the Christmas Cookies", "A Christmas drawing activity",
    "Sprinkles or icing faces? 🍪 Which cookie would your kid decorate first? 👇"),
 star("day10_basket", 25, 10, "Grandma Owl's Basket", "Tucked in the napkin was star number ten.",
      "Can your kid find golden star number 10?",
      "Pip packed a basket of warm cookies for Grandma Owl. \"Kindness is the coziest gift,\" Grandma Owl said, giving each of them a hug.",
      "Pick any square from Kindness Bingo and do it today!",
      "Kindness is the coziest gift. Check the cookie basket!"),
 # ---------- Thu 10 Dec  (last-minute gift angle starts at 20:00)
 cd("waddles_jokes_cd", 38, "joke", "DAY 16 ACTIVITY", "Can your kid tell a Christmas joke?", "Waddles has a whole page",
    ["Read them aloud", "Laugh together", "Make up your own", "Tell it to someone!"],
    "Can your kid tell a Christmas joke? 🐧 What do snowmen eat for breakfast? Comment your kid's guess!",
    "What do snowmen eat for breakfast? What do you call a bear with no socks on? Waddles has a whole page of Christmas jokes. Then make up your own joke and tell it to someone!\n\nComment your kid's guess 👇",
    "What Do Snowmen Eat for Breakfast? Christmas Jokes #shorts",
    "Day 16 of the Cozy Christmas Countdown: Waddles' Christmas jokes.",
    "Waddles' Christmas Jokes for Kids",
    "Christmas jokes for kids from Waddles the penguin, in the Cozy Christmas Countdown: read them together, then make up your own joke.",
    ["Can your kid tell a Christmas joke?", "What do snowmen eat for breakfast? Snowflakes!"],
    "Waddles' Christmas Jokes for Kids", "Read them together",
    "What do snowmen eat for breakfast? Snowflakes! ❄️ Now your kid's turn: tell us their best Christmas joke 👇"),
 cd("reading_fort", 52, "create", "DAY 23 ACTIVITY", "Can your kid build a cozy reading fort?", "blankets, pillows and a story",
    ["Build it with blankets", "Add pillows", "Read a story inside", "Then draw your fort!"],
    "Can your kid build a cozy reading fort? 🏕️ Blankets, pillows, a story inside, then draw the fort!",
    "Build a fort with blankets and pillows, read a story inside, then draw your fort! It's the Day 23 activity, the day before Christmas Eve.\n\nShare your kid's fort 👇",
    "Build a Cozy Reading Fort! #shorts",
    "Day 23 of the Cozy Christmas Countdown: build a reading fort.",
    "Build a Cozy Reading Fort: Christmas Activity for Kids",
    "A cozy Christmas activity from the Cozy Christmas Countdown: build a blanket fort, read a story inside, then draw your fort.",
    ["Can your kid build a cozy reading fort?", "Blankets, pillows, a story inside, then draw it!"],
    "Build a Cozy Reading Fort", "A screen-free Christmas activity",
    "What story would your kid read inside their fort? 📚👇"),
 gift("gift_certificate", 59, "LAST-MINUTE GIFT", "A Christmas gift you can print tonight", "25 days of cozy fun",
      ["25 Christmas stories", "Crafts & coloring pages", "Daily kindness missions", "A Champion certificate!"],
      "A Christmas gift you can print tonight 🎁 25 days of stories, crafts and kindness missions, and a Countdown Champion certificate at the end.",
      "Still looking for a little Christmas gift? The Cozy Christmas Countdown ends with a certificate for every kid who finds all 25 golden stars.",
      "A Christmas Gift You Can Print Tonight #shorts",
      "The Cozy Christmas Countdown: a printable 25-day Advent activity calendar for kids ages 4–8.",
      "Printable Advent Calendar for Kids: Cozy Christmas Countdown",
      "A last-minute Christmas gift you can print at home: the Cozy Christmas Countdown, a 25-day Advent activity calendar for kids ages 4–8, with a story, coloring page and craft for every day, daily kindness missions and a Countdown Champion certificate.",
      ["A Christmas gift you can print tonight!", "Twenty-five days of stories, crafts, and a champion certificate."],
      "Printable Advent Calendar for Kids", "Last-minute gift · print tonight",
      "Who would you print this for? Tag them 🎁👇"),
 # ---------- Fri 11 Dec
 star("day11_sledding", 27, 11, "The Sledding Hill", "At the bottom of the hill, star number eleven was sitting in the snow.",
      "Can your kid spot golden star number 11?",
      "Waddles zoomed down the hill on his belly. \"Wheeee!\" Pip and Juniper followed on the red sled, laughing all the way.",
      "Invite someone to play a game with you.",
      "Wheee! Look at the bottom of the sledding hill!"),
 cd("favorite_moment", 56, "create", "DAY 25 ACTIVITY", "What's your kid's favorite Christmas moment?", "draw it + 3 thankful things",
    ["Draw your favorite moment", "Three thankful things", "A keepsake page", "For Christmas Day"],
    "What's your kid's favorite Christmas moment? 🎄 Draw it, then write three things they're thankful for.",
    "Draw your favorite moment from this Christmas, then write three things you're thankful for. It's the very last page of the countdown, for Christmas Day.\n\nTell us your kid's favorite moment so far 👇",
    "My Favorite Christmas Moment: Drawing Page #shorts",
    "Day 25 of the Cozy Christmas Countdown: my favorite Christmas moment.",
    "My Favorite Christmas Moment: Thankful Drawing Page for Kids",
    "A Christmas Day keepsake page from the Cozy Christmas Countdown: draw your favorite moment from this Christmas and write three things you're thankful for.",
    ["What's your kid's favorite Christmas moment?", "Draw it, then write three things you're thankful for."],
    "My Favorite Christmas Moment", "A thankful keepsake page",
    "What's your kid's favorite Christmas moment so far? 🎄👇"),
 gift("gift_paper_chain", 57, "PRINT TONIGHT", "It's not too late for a countdown!", "color, cut and tear one off",
      ["25 paper chain strips", "Color and cut them out", "Tear one off each morning", "Gone? It's Christmas!"],
      "It's not too late for a countdown! ⛓️ Color the paper chain strips, link them up, and tear one off every morning until Christmas.",
      "Color the strips, cut along the lines and link them together. Tear one off every morning: when the chain is gone, it's Christmas!",
      "It's Not Too Late for a Christmas Countdown! #shorts",
      "The paper chain countdown from the Cozy Christmas Countdown, a printable Advent calendar for kids.",
      "Christmas Paper Chain Countdown for Kids (Printable)",
      "A printable Christmas paper chain countdown for kids from the Cozy Christmas Countdown: color the strips, link them together and tear one off every morning until Christmas.",
      ["It's not too late for a Christmas countdown!", "Color the paper chain, and tear one off every morning."],
      "Christmas Paper Chain Countdown", "Printable · start tonight",
      "How many paper chain rings would your kid tear off today? ⛓️👇", pad=True),
 # ---------- Sat 12 Dec
 star("day12_gift_tags", 29, 12, "Pretty Gift Tags", "On the last gift tag, someone had already drawn a star.",
      "Can your kid find golden star number 12?",
      "Juniper made gift tags for every present: one with a bell, one with a tree, one with a snowflake. \"Every gift needs a name on it,\" she said.",
      "Make a gift tag for someone's present, or help wrap a gift.",
      "Every gift needs a name on it. Check the last gift tag!"),
 cd("star_tracker", 6, "track", "MY STAR TRACKER", "How many stars has your kid colored?", "one star for every day",
    ["Color one star a day", "December 1st to 25th", "Fill the lantern", "Count them together!"],
    "How many stars has your kid colored so far? ⭐ Color one star each day. When all 25 are colored, the lantern is full!",
    "Color one star each day after you finish. When all 25 are colored, the lantern is full! Today is December 12th.\n\nHow many stars is your kid on? 👇",
    "How Many Stars So Far? Advent Star Tracker #shorts",
    "The star tracker from the Cozy Christmas Countdown: color one star a day until Christmas.",
    "Advent Star Tracker for Kids: Color One Star a Day",
    "A printable Advent star tracker from the Cozy Christmas Countdown: color one star each day from December 1st to 25th. When all 25 are colored, the lantern is full.",
    ["How many stars has your kid colored so far?", "Color one each day. When all twenty-five are done, the lantern is full!"],
    "Advent Star Tracker for Kids", "Color one star a day",
    "Today is star #12 ⭐ How many has your kid colored? 👇", pad=True),
 dict(A, kind="A", book="coloring", key="gift_bundle", pdf_page=15, num=4, hook_type="gift", tag="3 BOOKS IN 1",
      hook="One gift, three Christmas books", sub="coloring, activities & a countdown",
      inside_title="What's in the bundle", layers=["50 coloring pages", "70 fun activities", "25 days of Advent magic", "Ages 3–8 · print at home"],
      facts="instant PDF download", page_title="From the coloring book", page_extra="Page 4 of 50", more_title="3 books in 1",
      s4_sub=["Coloring + activities + countdown", "Instant download"], pin_cta="See the bundle", pin_link=BUNDLE_LINK,
      swipe_text="swipe to see a page", page_cut=1150,
      tt="One gift, three Christmas books 🎁 50 coloring pages, 70 fun activities and 25 days of Advent magic. Printable, link in bio.",
      ig="One gift, three Christmas books\n\n“Whoosh! A soft snowball fight! Everybody giggled.” That's page 4 of 50 in our Cozy Christmas coloring story, starring Pip, Juniper and Waddles.\n\nThe Ultimate Christmas Activity Bundle has all three Cozy Christmas printables in one download, for kids ages 3–8: 50 coloring pages + 70 fun activities + 25 days of advent magic. Instant download.\nLink in bio.",
      tags=["#lastminutegifts", "#christmasprintables", "#coloringforkids", "#christmasactivities"],
      yt="One Gift, Three Christmas Books for Kids #shorts",
      ytd="The Ultimate Christmas Activity Bundle: 50 coloring pages, 70 activities and 25 days of Advent fun.",
      pt="Ultimate Christmas Activity Bundle for Kids (Printable)",
      pd="A last-minute printable gift for kids ages 3–8: the Cozy Christmas Coloring Book, Activity Book and Countdown in one download. 50 coloring pages, 70 fun activities and 25 days of advent magic.",
      vo=["One gift, three Christmas books.", "Fifty coloring pages, seventy activities, and a twenty-five day countdown.", CTA_B],
      pin_title="One Gift, Three Christmas Books", pin_sub="Ultimate Christmas Activity Bundle", cover="/home/claude/molly-posts/wonder-kidz-studio/site/img/ultimate-christmas-activity-bundle.jpg",
      ig_first="Which would your kid open first: coloring, activities or the countdown? 🎁👇"),
 # ---------- Sun 13 Dec
 star("day13_starry_night", 31, 13, "The Starry Night", "One little star floated down and landed in the lantern.",
      "Can your kid spot star number 13?",
      "That night, the sky over Snuggle Woods was full of stars. \"I see a star shaped like a cookie,\" said Pip. \"I see one shaped like a sled!\" said Waddles.",
      "Before bed, tell someone one thing you loved about today.",
      "The night sky is full of stars. Which one floats into the lantern?"),
 act("cozy_words", 42, 36, "challenge", "WORD SEARCH", "Can your kid find all 8 Christmas words?",
     "TREE · SNOW · GIFT · BELL · STAR…", ["Letter spotting", "Reading practice", "Across and down", "Race a grown-up!"], "just a pencil",
     "Can your kid find all 8 Christmas words? 🔤 TREE, SNOW, GIFT, BELL, STAR, SLED, COCOA, SCARF. Race a grown-up!",
     "Find the hidden words before the fair opens! Words go across and down: TREE, SNOW, GIFT, BELL, STAR, SLED, COCOA and SCARF.\n\nComment which word your kid found first 👇",
     ["#wordsearch", "#readingpractice"], "Find All 8 Christmas Words! Word Search #shorts",
     "A Christmas word search for kids: 8 words, across and down.", "Christmas Word Search for Kids: 8 Cozy Words (Printable)",
     "A Christmas word search for kids: find TREE, SNOW, GIFT, BELL, STAR, SLED, COCOA and SCARF, across and down.",
     ["Can your kid find all eight Christmas words?", "Tree, snow, gift, bell, star, sled, cocoa, and scarf!"],
     "Christmas Word Search: 8 Cozy Words", "A word search for kids",
     "Which word did your kid find first? 🔤👇"),
 gift("gift_start_now", 8, "STILL TIME", "12 days to go: start the countdown tonight", "print, color & begin",
      ["Make a paper chain", "A story a day", "Kindness missions", "Ends on Christmas Day"],
      "12 days to Christmas: start the countdown tonight 🌟 Print it, make the paper chain, and find a golden star every day.",
      "It's not too late! Make your countdown paper chain tonight, then draw what you hope to find this Christmas. Each morning, tear off one ring. When the chain is gone, it's Christmas!",
      "12 Days to Go: Start a Christmas Countdown Tonight #shorts"[:60],
      "The Cozy Christmas Countdown: a printable 25-day Advent activity calendar for kids ages 4–8.",
      "Printable Christmas Countdown for Kids: Start Tonight",
      "It's not too late to start an Advent countdown: the Cozy Christmas Countdown is a printable activity calendar for kids ages 4–8, with a paper chain, a story, coloring page and craft for every day, and daily kindness missions.",
      ["Twelve days to go. Start the countdown tonight!", "Make the paper chain, and find a golden star every day."],
      "Start a Christmas Countdown Tonight", "12 days to go · printable",
      "Is your family doing an Advent countdown this year? 🌟👇"),
]
