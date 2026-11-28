# Batch 5 food close-ups (9 slides each). Numbers from the sources listed in lib.py.
from lib import closeup, US, FS, FDAF, MSU, CDC

closeup("breakfast", "English muffin", "bread", "1 English muffin", 26, 2, FS, "An English muffin is *about two carb choices*.", "Half the carbs of most bagels.",
    ("1 toasted bagel", "57 g", "1 English muffin", "26 g", "Same toppings fit.", FS),
    ("Split it", "Half an English muffin is one carb choice."), ("Whole wheat", "Brings a little more fiber."),
    "Top with egg and cheese for a full breakfast.", "Make an *English muffin sandwich* this week.", "Egg, cheese and tomato.",
    "Send this to your breakfast sandwich friend.", "What goes on your English muffin?", ["breakfastideas", "bread"])
closeup("eatingout", "Hamburger bun", "bread", "1 hamburger bun", 21, 0.9, FS, "A hamburger bun is *most of a burger's carbs*.", "",
    ("Full bun", "21 g", "Lettuce wrap", "about 1 g", "Crunchy and cold.", FS),
    ("Open-face", "Half the bun, same burger."), ("Whole wheat buns", "About 2 g of fiber."),
    "Load the bun with tomato, onion and pickles.", "Try your next burger *open-face*.", "",
    "Send this to your burger friend.", "Bun or lettuce wrap?", ["burgers", "bread"])
closeup("basics", "Watermelon", "berries", "1 cup of diced watermelon", 11, None, US, "A cup of watermelon is *less than one* carb choice.", "",
    ("1 cup pineapple", "22 g", "1 cup watermelon", "11 g", "Half the carbs.", US),
    ("Mostly water", "That's why a cup counts for less."), ("Portion still counts", "Three cups is more than an apple."),
    "Pair it with feta and mint.", "Have *a cup of watermelon* with lunch this week.", "",
    "Send this to your summer fruit friend.", "Watermelon with salt?", ["fruit", "summer"])
closeup("basics", "Cantaloupe", "berries", "1 cup of cantaloupe cubes", 13, None, US, "A cup of cantaloupe is *about 13 g*.", "",
    ("¾ cup grapes", "23 g", "1 cup cantaloupe", "13 g", "Bigger portion, fewer carbs.", FDAF),
    ("Ripe check", "Sweet smell at the stem end."), ("Cube it", "Ready-cut fruit gets eaten."),
    "Pair it with cottage cheese.", "Cut *a cantaloupe* this week.", "Keep cubes in the fridge.",
    "Send this to your melon friend.", "Cantaloupe or honeydew?", ["fruit", "melon"])
closeup("basics", "Pineapple", "berries", "1 cup of pineapple chunks", 22, None, US, "A cup of pineapple is *about 22 g*.", "",
    ("1 cup chunks", "22 g", "2 slices", "13 g", "Slices are a smaller portion.", FDAF),
    ("Grill it", "Sweeter and caramelized."), ("Half a cup", "About 11 g."),
    "Pair with cottage cheese or yogurt.", "Have *half a cup of pineapple* with yogurt.", "",
    "Send this to your tropical fruit friend.", "Fresh or grilled pineapple?", ["fruit", "pineapple"])
closeup("basics", "Peach", "apple", "1 medium peach", 14, None, US, "A medium peach is *under one* carb choice.", "",
    ("1 mango", "35 g", "1 medium peach", "14 g", "Summer fruit, fewer carbs.", FS),
    ("Grilled peaches", "Taste like dessert."), ("Canned peaches", "Choose packed in water or juice."),
    "Pair with cottage cheese.", "Grill *a peach* for dessert this week.", "",
    "Send this to your peach-loving friend.", "Fresh or grilled peaches?", ["fruit", "summer"])
closeup("basics", "Kiwi", "apple", "1 medium kiwi", 11, 2.3, FS, "One kiwi is *under one* carb choice.", "",
    ("1 banana", "27 g", "1 kiwi", "11 g", "Small and sweet.", FS),
    ("Eat the skin", "It's edible and adds fiber."), ("Cut and scoop", "Halve it and use a spoon."),
    "Pair with yogurt.", "Add *a kiwi* to your lunchbox this week.", "",
    "Send this to your fruit friend.", "Do you eat the kiwi skin?", ["fruit", "kiwi"])
closeup("basics", "Cherries", "berries", "1 cup of sweet cherries", 26, 1, FDAF, "A cup of cherries is *about 26 g*.", "That's about 21 cherries.",
    ("1 cup cherries", "26 g", "½ cup cherries", "about 11 g", "Count out about 10.", MSU),
    ("Count them", "About 10 cherries is half a cup."), ("Frozen cherries", "Great in yogurt."),
    "Pair with a few almonds.", "Count out *10 cherries* for a snack.", "",
    "Send this to your cherry friend.", "Fresh or frozen cherries?", ["fruit", "cherries"])
closeup("basics", "Pear", "apple", "1 medium pear", 26, 5.1, FS, "A pear has *5 g of fiber*.", "",
    ("1 cup apple juice", "29 g", "1 pear", "26 g", "And the fiber stays.", FS),
    ("Keep the skin", "Most of the fiber."), ("Ripe check", "Press near the stem."),
    "Pair with cheddar or blue cheese.", "Have *a pear with cheese* this week.", "",
    "Send this to your pear-loving friend.", "Favorite pear?", ["fruit", "fiber"])
closeup("basics", "Blueberries", "berries", "1 cup of blueberries", 21, 3.5, FS, "A cup of blueberries is *about 21 g*.", "",
    ("1 cup blueberries", "21 g", "1 cup raspberries", "15 g", "Raspberries have more fiber.", FS),
    ("Frozen", "Cheaper and always ready."), ("Half a cup", "About 10 g."),
    "Pair with plain yogurt.", "Add *half a cup of blueberries* to breakfast.", "",
    "Send this to your berry friend.", "Fresh or frozen blueberries?", ["fruit", "berries"])
closeup("basics", "Walnuts", "bowl", "1 ounce of walnuts", 4, 1.9, FS, "An ounce of walnuts has *about 4 g of carbs*.", "",
    ("1 oz pretzels", "23 g", "1 oz walnuts", "4 g", "Crunchy and filling.", FS),
    ("About 14 halves", "Is one ounce."), ("On salads", "Instead of croutons."),
    "Pair with an apple.", "Add *walnuts to a salad* this week.", "",
    "Send this to your nut friend.", "Walnuts on salads?", ["nuts", "snackideas"])
closeup("basics", "Almonds", "bowl", "1 ounce of almonds", 5.6, 3.3, FS, "About 23 almonds is *one ounce*.", "",
    ("1 granola bar", "about 15 g", "1 oz almonds", "5.6 g", "Protein and fiber.", CDC),
    ("Pre-portion", "Small containers."), ("Roasted or raw", "Similar carbs."),
    "Pair with a piece of fruit.", "Portion *one ounce* of almonds for tomorrow.", "",
    "Send this to your almond friend.", "Raw or roasted almonds?", ["nuts", "snackideas"])
closeup("basics", "Peanuts", "bowl", "1 ounce of peanuts", 4.6, 2.4, FS, "An ounce of peanuts is *about 28 peanuts*.", "",
    ("1 oz pretzels", "23 g", "1 oz peanuts", "4.6 g", "Salty swap.", FS),
    ("Peanut butter", "Ground peanuts. Check for added sugar."), ("In-shell", "Slower eating."),
    "Pair with an apple.", "Try *in-shell peanuts* this week.", "",
    "Send this to your peanut friend.", "In-shell or shelled?", ["nuts", "snackideas"])
closeup("basics", "Sweet corn", "plate", "1 cup of sweet corn kernels", 29, 4.2, FS, "A cup of corn is *about two carb choices*.", "",
    ("1 cup corn", "29 g", "1 cup green beans", "about 6 g", "Swap one side.", FS),
    ("A starch", "Corn goes with rice and potatoes."), ("Corn on the cob", "One ear is a good portion."),
    "Pair with grilled chicken and a salad.", "Count corn as *your starch* next meal.", "",
    "Send this to your corn lover.", "On or off the cob?", ["vegetables", "corn"])
closeup("basics", "Grapes", "berries", "¾ cup of grapes", 23, 1, FDAF, "¾ cup of grapes is *about 23 g*.", "",
    ("¾ cup grapes", "23 g", "8 strawberries", "11 g", "Half the carbs.", FDAF),
    ("Count them", "Into a bowl, not from the bag."), ("Freeze them", "Eat slowly."),
    "Pair with cheese.", "Freeze *a bag of grapes* this week.", "",
    "Send this to your grape friend.", "Red or green grapes?", ["fruit", "grapes"])
