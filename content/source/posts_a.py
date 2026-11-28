from lib import *

# ================================================================ HOLIDAYS
post("holidays", "The holiday plate, by the numbers", "Holiday table", [
 H("Your holiday plate has a *carb leaderboard*.", "Some sides are big. Some are almost zero.", "plate", "Save this"),
 S("0 g", "carbs in 4 ounces of roast turkey or ham", "Protein is the free space on the plate.", MD, "plate"),
 S("6 g", "carbs in ½ cup of turkey gravy", "Less than most people guess.", MD),
 S("36 g", "carbs in 1 cup of mashed potatoes", "About the same as a medium baked potato.", MD),
 S("37 g", "carbs in ½ cup of sweet potato casserole", "The topping adds up fast.", MD),
 S("12 g", "carbs in 1 cup of green bean casserole", "A good side to fill space.", MD),
 P("Build from the low end", "Turkey, green beans and collards first. Then pick the one big side you love most."),
 LN("Pick your *favorite* big side.", "Not a spoonful of all of them."),
 T("Before dinner, choose *one big side* you really want.", "Fill the rest with turkey and greens."),
], "Send this to whoever hosts the holiday dinner.", "Turkey and gravy are lighter than most people think. Which big side would you pick?", ["holidayeating", "carbcounting"])

post("holidays", "Pie slices compared", "Holiday table", [
 H("Not all pie slices are *equal*.", "Apple, pumpkin or pecan: the numbers differ a lot.", "box"),
 S("41 g", "carbs in 1/8 of a 9-inch pumpkin pie", "", MD, "box"),
 S("40 g", "carbs in 1/6 of an 8-inch apple pie", "", MD, "box"),
 S("64 g", "carbs in 1/8 of a 9-inch pecan pie", "The sweet filling is the difference.", MD, "box"),
 SW("Pecan pie, 1 slice", "64 g carbs", "Pumpkin pie, 1 slice", "41 g carbs", "Same celebration, about 23 g apart.", MD),
 P("Thinner slice, same joy", "Ask for half a slice and enjoy it slowly with coffee."),
 P("Leave some crust", "Crust carries a good share of the carbs in any pie."),
 T("This year, pick *one pie* and a thin slice.", "Skip the sampler plate."),
], "Send this to the family pie baker.", "Pumpkin, apple or pecan: which one is your must-have?", ["holidayeating", "dessert"])

post("holidays", "Cranberry sauce surprise", "Holiday table", [
 H("That little scoop of cranberry sauce has *25 g of carbs*.", "Canned sauce is mostly sugar.", "berries"),
 S("25 g", "carbs in ¼ cup of canned cranberry sauce", "About the same as a cup of orange juice.", MD, "berries"),
 S("7 g", "carbs in 1 tablespoon of cranberry sauce", "A spoonful still tastes like the holiday.", FS),
 P("Use it like a sauce", "One tablespoon next to the turkey gives the flavor for a fraction of the carbs."),
 P("Try fresh cranberries", "Homemade relish lets you choose how much sugar goes in."),
 LN("Small spoon. *Same tradition*.", ""),
 P("Watch the other sweet sides", "Sweet potato casserole and rolls with honey butter add up on the same plate."),
 T("Serve cranberry sauce with a *tablespoon*, not a ladle.", "See if anyone notices."),
], "Send this to the cranberry sauce lover.", "Canned or homemade cranberry sauce at your table?", ["holidayeating", "carbcounting"])

post("holidays", "Stuffing, rolls or potatoes", "Holiday table", [
 H("Stuffing, rolls or potatoes? *Here are the numbers*.", "Pick your favorite, then enjoy it.", "bread"),
 S("44 g", "carbs in 1 cup of moist bread stuffing", "", FS, "bread"),
 S("36 g", "carbs in 1 cup of mashed potatoes", "", MD, "plate"),
 S("13 g", "carbs in 1 dinner roll", "", MD, "bread"),
 S("29 g", "carbs in 1 piece of cornbread", "About 2 ounces.", MD, "bread"),
 P("Half a cup changes it", "Half a cup of stuffing is about 22 g. That is a real portion, not a crumb."),
 P("One starch, chosen", "Stuffing and rolls and potatoes together can pass 90 g before dessert."),
 T("Choose *one starch* to enjoy fully this year.", "Take a half cup and savor it."),
], "Send this to your Thanksgiving table.", "Stuffing, rolls or potatoes: which would you keep?", ["holidayeating", "carbcounting"])

post("holidays", "Game day snack board", "Game day", [
 H("Game day snacks: *which bowl* goes furthest?", "Same 1-ounce handful, different numbers.", "bowl"),
 S("14 g", "carbs in 1 ounce of potato chips", "About 15 to 20 chips.", FS, "box"),
 S("19 g", "carbs in 1 ounce of tortilla chips", "", FS, "box"),
 S("23 g", "carbs in 1 ounce of hard pretzels", "Pretzels are not the lighter pick.", FS, "box"),
 S("19 g", "carbs in 3 cups of air-popped popcorn", "A big bowl for the number.", US, "bowl"),
 S("3 g", "carbs in 1 tablespoon of hummus", "Pair dips with cut vegetables.", FS),
 P("Plate it at kickoff", "Fill a small plate, then refill once at halftime."),
 T("This game day, put *one portion* on a plate.", "Leave the bags in the kitchen."),
], "Send this to your game day crew.", "Chips, pretzels or popcorn on game day?", ["gameday", "snackideas"])

post("holidays", "Easter brunch math", "Brunch plan", [
 H("Pancakes plus syrup adds up to *about 44 g*.", "Here is how brunch numbers stack.", "bread"),
 S("17 g", "carbs in 2 plain 4-inch pancakes", "", FS, "bread"),
 S("13 g", "carbs in 1 tablespoon of maple syrup", "Most pours are 2 or more tablespoons.", FS),
 S("17 g", "carbs in 1 tablespoon of honey", "Honey is not lighter than syrup.", US),
 P("Do the stack math", "Two small pancakes and two tablespoons of syrup come to about 44 g."),
 P("Berries on top", "A cup of strawberry halves adds 12 g with fiber, instead of more syrup."),
 P("Eggs and ham first", "Build the plate with protein, then add one sweet item."),
 T("Measure *one tablespoon* of syrup before you pour.", "Then decide if you want more."),
], "Send this to whoever makes brunch.", "Pancakes or waffles at your brunch?", ["brunch", "carbcounting"])

post("holidays", "Summer cookout plate", "Cookout", [
 H("The cookout plate: *bun, chips and slaw* add up.", "Here is what each piece brings.", "plate"),
 S("28 g", "carbs in a plain cheeseburger on a bun", "Most of it is the bun.", FS, "bread"),
 S("14 g", "carbs in 1 ounce of potato chips", "", FS),
 S("15 g", "carbs in 1 cup of homemade coleslaw", "The dressing adds sugar.", MD),
 S("10 g", "carbs in ½ cup of green peas", "Peas and corn are starchy vegetables.", FS),
 P("Try open-face", "Half a bun keeps the burger feel and trims about half the bread."),
 P("Grill vegetables", "Peppers, zucchini and onions fill the plate with very few carbs."),
 T("At the next cookout, try an *open-face burger*.", "Add grilled vegetables on the side."),
], "Send this to the grill master.", "Burger or hot dog at a cookout?", ["cookout", "carbcounting"])

post("holidays", "Office holiday party", "Party plan", [
 H("The office party has *eight trays*. You need a plan.", "Four moves that work.", "drink"),
 P("Eat before you go", "Arriving hungry makes every tray look like dinner."),
 P("Scan the whole table first", "Pick two things you really want instead of a bite of everything."),
 S("39 g", "carbs in a 12-ounce can of regular cola", "Drinks count before the food does.", US, "drink"),
 P("Hold sparkling water", "A glass in your hand slows the grazing."),
 P("Stand away from the snacks", "Talk near the door, not next to the chips."),
 LN("Celebrate the people, *not the trays*.", ""),
 T("Before the next party, *eat a normal meal*.", "Then go enjoy your coworkers."),
], "Send this to your work friend going to the party.", "What is always on the table at your office party?", ["holidayparty", "worklife"])

post("holidays", "Christmas morning", "Holiday table", [
 H("Christmas morning starts with *cinnamon rolls and juice*.", "Small changes that keep the magic.", "drink"),
 S("26 g", "carbs in 1 cup of orange juice", "", US, "drink"),
 S("15 g", "carbs in 1 medium orange", "Plus about 3 g of fiber.", FS, "orange"),
 P("Pour a small glass", "A juice glass instead of a tall one cuts the portion in half."),
 P("Add eggs to the table", "A breakfast casserole or scrambled eggs makes the sweet rolls go further."),
 P("Share the cinnamon roll", "Half a roll with eggs and fruit still feels like Christmas."),
 LN("Keep the magic. *Shrink the glass*.", ""),
 T("This Christmas, serve juice in *small glasses*.", "Put whole oranges in a bowl too."),
], "Send this to the family member who makes Christmas breakfast.", "What is on your Christmas morning table?", ["christmas", "carbcounting"])

post("holidays", "Holiday leftovers", "Holiday table", [
 H("Day four of *leftovers*. Make them work for you.", "Portion now, thank yourself later.", "bowl"),
 P("Portion while it is warm", "Pack single servings instead of one big container."),
 S("13 g", "carbs in 1 dinner roll", "Leftover rolls are easy to overdo.", MD, "bread"),
 P("Turkey is the flexible one", "Turkey salad, soup or lettuce wraps keep the protein going."),
 P("Freeze the carb sides", "Stuffing and potatoes freeze well. Out of sight means fewer daily servings."),
 P("Add vegetables to everything", "Turkey soup with lots of vegetables stretches every bowl."),
 S("36 g", "carbs in 1 cup of leftover mashed potatoes", "Half a cup is a fair reheated side.", MD, "plate"),
 T("Pack today's leftovers in *single portions*.", "Freeze half of the starchy sides."),
], "Send this to the leftovers king or queen.", "Which leftover lasts longest in your house?", ["holidayeating", "mealprep"])

# ================================================================ EATING OUT
post("eatingout", "Pizza crust compared", "Order smart", [
 H("Pizza night? *The crust* decides most of the carbs.", "Same cheese slice, three crusts.", "plate"),
 S("22 g", "carbs in 1 thin crust cheese slice", "1/8 of a 12-inch pizza.", FS, "plate"),
 S("26 g", "carbs in 1 regular crust cheese slice", "", FS, "plate"),
 S("30 g", "carbs in 1 thick crust cheese slice", "", FS, "plate"),
 SW("3 thick crust slices", "90 g carbs", "2 thin slices + salad", "about 47 g carbs", "Salad adds a few grams, mostly fiber.", FS),
 P("Salad first", "A side salad before the pizza makes two slices feel like plenty."),
 P("Pile on vegetables", "Peppers, mushrooms and onions add flavor and volume."),
 T("Next pizza night, try *thin crust* and a side salad.", "Plate your slices and close the box."),
], "Send this to your pizza night partner.", "Thin, regular or thick crust?", ["pizzanight", "eatingout"])

post("eatingout", "Burger and fries", "Order smart", [
 H("The fries carry *more carbs* than the burger.", "The side is the big number.", "plate"),
 S("28 g", "carbs in a plain cheeseburger on a bun", "", FS, "bread"),
 S("50 g", "carbs in a medium order of french fries", "", FS, "plate"),
 SW("Burger + medium fries", "about 78 g", "Burger + side salad", "about 33 g", "Salad adds a few grams before dressing.", FS),
 P("Ask for the swap", "Most places will trade fries for a salad, fruit or vegetables."),
 P("Or share the fries", "Half an order split with the table is about 25 g."),
 P("Skip the sweet drink", "A regular soda can add 39 g on top."),
 T("At your next burger stop, *swap or share* the fries.", "Keep the burger."),
], "Send this to your burger buddy.", "Fries or onion rings?", ["eatingout", "burgers"])

post("eatingout", "Mexican restaurant numbers", "Order smart", [
 H("The *chip basket* is gone before the food arrives.", "Mexican food numbers, side by side.", "bowl"),
 S("19 g", "carbs in 1 ounce of tortilla chips", "About 10 to 15 chips.", FS, "box"),
 S("11 g", "carbs in 1 six-inch corn tortilla", "", TAMU, "bread"),
 S("41 g", "carbs in 1 cup of black beans", "Plus 15 g of fiber.", US, "bowl"),
 S("45 g", "carbs in 1 cup of white rice", "", US, "bowl"),
 P("Count your chips", "Put one handful on your plate, then move the basket."),
 P("Rice or beans, not both", "Choosing one side saves about 40 g. Beans bring the fiber."),
 P("Fajitas build well", "Load the vegetables and meat, use two corn tortillas."),
 T("Next time, put *one handful* of chips on your plate.", "Then send the basket away."),
], "Send this to your taco Tuesday crew.", "Tacos, fajitas or a burrito?", ["eatingout", "mexicanfood"])

post("eatingout", "Chinese takeout numbers", "Takeout night", [
 H("Takeout comes with *a quart of rice*. Here is the math.", "Rice, noodles and sauces compared.", "bowl"),
 S("45 g", "carbs in 1 cup of steamed white rice", "", US, "bowl"),
 S("42 g", "carbs in 1 cup of fried rice", "", FS, "bowl"),
 S("44 g", "carbs in 1 cup of cooked rice noodles", "", FS, "bowl"),
 S("7 g", "carbs in 1 tablespoon of hoisin sauce", "Sweet sauces add up by the spoonful.", FS),
 P("Measure the rice", "Takeout containers often hold two to three cups. Scoop one portion."),
 P("Order a steamed dish", "Steamed chicken or shrimp with vegetables, sauce on the side."),
 T("With your next takeout, *measure your rice*.", "Save the rest for tomorrow."),
], "Send this to your takeout night buddy.", "What is your go-to takeout order?", ["takeout", "eatingout"])

post("eatingout", "Italian restaurant pasta", "Order smart", [
 H("Restaurant pasta can be *three cups* on one plate.", "Here is what that means.", "bowl"),
 S("43 g", "carbs in 1 cup of cooked spaghetti", "", US, "bowl"),
 P("Do the plate math", "A three-cup restaurant portion is about 130 g of carbs before bread."),
 S("37 g", "carbs in 1 cup of whole wheat spaghetti", "With about 6 g of fiber.", FS, "bowl"),
 P("Ask for a half portion", "Many places offer lunch or half portions of pasta."),
 P("Add protein", "Chicken, shrimp or meatballs make one cup more filling."),
 P("Box half right away", "Ask for a box when the plate arrives."),
 T("Next Italian dinner, *box half* before you start.", "Add a side salad."),
], "Send this to your pasta-loving friend.", "What is your go-to pasta dish?", ["eatingout", "pasta"])

post("eatingout", "Diner breakfast", "Order smart", [
 H("A big diner bagel can carry *57 g of carbs*.", "Diner breakfast numbers.", "bread"),
 S("57 g", "carbs in 1 toasted bagel", "", FS, "bread"),
 S("13 g", "carbs in 1 slice of white toast", "", FS, "bread"),
 S("17 g", "carbs in 2 plain 4-inch pancakes", "Diner pancakes are often much bigger.", FS, "bread"),
 SW("1 bagel", "57 g carbs", "2 slices of toast", "26 g carbs", "Both come with eggs at most diners.", FS),
 P("Eggs as the anchor", "Build the order around eggs, then choose one carb side."),
 P("Ask for fruit or tomatoes", "Many diners swap hash browns for fruit or sliced tomatoes."),
 T("Next diner visit, choose *one carb side* with your eggs.", "Toast, potatoes or a pancake."),
], "Send this to your Sunday diner crew.", "Pancakes or eggs at the diner?", ["eatingout", "breakfastideas"])

post("eatingout", "Steakhouse potato", "Order smart", [
 H("The steakhouse potato is often *the large one*.", "Size changes everything.", "plate"),
 S("37 g", "carbs in 1 medium baked potato", "", US, "plate"),
 S("63 g", "carbs in 1 large baked potato", "", US, "plate"),
 S("24 g", "carbs in 1 medium baked sweet potato", "With about 4 g of fiber.", US, "plate"),
 P("Share the potato", "Half a large potato is about the same as a whole medium one."),
 P("Steak and vegetables first", "Grilled vegetables or a wedge salad fill the plate."),
 P("Keep the skin", "The skin carries much of the fiber."),
 T("At the steakhouse, *share the potato* or pick a vegetable side.", "Enjoy the steak."),
], "Send this to your steak night partner.", "What side do you order with steak?", ["eatingout", "steakhouse"])

post("eatingout", "Drive-thru order", "Order smart", [
 H("Your drive-thru order, *added up*.", "Burger, fries and a drink.", "drink"),
 S("28 g", "carbs in a plain cheeseburger", "", FS, "bread"),
 S("50 g", "carbs in medium fries", "", FS),
 S("39 g", "carbs in a 12-ounce regular cola", "A large cup holds much more.", US, "drink"),
 P("The total", "Burger, medium fries and a small cola come to about 117 g."),
 SW("Regular cola", "39 g carbs", "Water or diet soda", "about 0 g", "The easiest swap on the menu.", US),
 P("Pick one side", "Fries or a regular drink, not both."),
 T("Decide your *go-to drive-thru order* now.", "No menu stress next time."),
], "Send this to your road trip co-pilot.", "What is your drive-thru order?", ["eatingout", "fastfood"])

post("eatingout", "Sandwich shop bread", "Order smart", [
 H("Two slices of bread is *26 g* before the filling.", "Sandwich numbers.", "bread"),
 S("13 g", "carbs in 1 slice of white bread", "", FS, "bread"),
 S("13 g", "carbs in 1 slice of whole wheat bread", "Same carbs, more fiber.", FS, "bread"),
 S("33 g", "carbs in 1 white pita", "", FS, "bread"),
 P("Open-face it", "One slice with a full topping halves the bread."),
 P("Try a bowl or salad version", "Many shops offer the same fillings without the bread."),
 P("Load the vegetables", "Extra vegetables are usually free and add crunch."),
 T("Next sandwich, try it *open-face*.", "Pile on the vegetables."),
], "Send this to your lunch break partner.", "What is your usual sandwich order?", ["eatingout", "lunchideas"])

# ================================================================ DRINKS
post("drinks", "Soda, can vs bottle", "What's in your cup", [
 H("A 20-ounce soda counts as *one serving* now.", "The FDA changed the label.", "drink"),
 S("39 g", "carbs in a 12-ounce can of regular cola", "", US, "drink"),
 P("The label rule changed", "Packages between one and two servings, like a 20-ounce soda, must be labeled as one serving."),
 P("Bigger bottles get two columns", "A 24-ounce bottle shows per serving and per bottle."),
 L("serving", "Read the serving line", "If the bottle is the serving, every number is for the whole bottle."),
 P("Fountain cups are bigger still", "A large fountain drink can hold several cans' worth of soda."),
 SW("Regular cola, 12 oz", "39 g carbs", "Diet soda or sparkling water", "about 0 g", "Read the can to check.", US),
 T("Read the label on *one bottle* in your fridge.", "Is it one serving or two?"),
], "Send this to your soda-loving friend.", "Can, bottle or fountain?", ["drinks", "nutritionlabel"])

post("drinks", "Juice compared", "What's in your cup", [
 H("Grape juice has *more carbs* than orange juice.", "Three juices, one cup each.", "drink"),
 S("26 g", "carbs in 1 cup of orange juice", "", US, "drink"),
 S("29 g", "carbs in 1 cup of apple juice", "", FS, "drink"),
 S("38 g", "carbs in 1 cup of grape juice", "", FS, "drink"),
 S("19 g", "carbs in 1 medium apple", "Plus about 3 g of fiber.", FS, "apple"),
 P("Fiber stays in the fruit", "Juice keeps the sugar and leaves most of the fiber behind."),
 P("Small glass if you love it", "A 4-ounce juice glass is half the portion of a cup."),
 T("Tomorrow, eat the *whole fruit* instead of juice.", "Drink water with it."),
], "Send this to someone who starts the day with juice.", "Which juice is in your fridge?", ["drinks", "carbcounting"])

post("drinks", "Sweet tea vs unsweet", "What's in your cup", [
 H("One glass of sweet tea: *23 g*. Unsweet: almost zero.", "Same tea, very different cup.", "drink"),
 S("23 g", "carbs in 1 cup of sweetened iced tea", "", FS, "drink"),
 S("1 g", "or less in 1 cup of unsweetened iced tea", "", FS, "drink"),
 P("Try half and half", "Mixing sweet and unsweet cuts the sugar in half and keeps the taste."),
 P("Sweeten at home", "Making your own lets you choose how sweet."),
 P("Watch the bottle size", "A tall bottle can hold two cups or more."),
 LN("Sweet tea is tradition. *The glass size* is yours.", ""),
 T("Make your next glass *half sweet, half unsweet*.", "Taste the difference."),
], "Send this to your sweet tea family.", "Sweet or unsweet?", ["drinks", "sweettea"])

post("drinks", "Milk has carbs", "What's in your cup", [
 H("A cup of milk has *12 g of carbs*.", "Milk sugar counts too.", "drink"),
 S("12 g", "carbs in 1 cup of milk", "Nonfat, 1%, 2% or whole.", MICH, "drink"),
 P("The fat level doesn't change it", "Skim and whole milk carry about the same carbs."),
 P("Alternatives vary a lot", "Unsweetened almond or soy drinks are usually lower. Sweetened ones add sugar."),
 L("added", "Check added sugars", "Plain milk has none. Flavored milks and sweetened alternatives do."),
 P("Count it in coffee too", "A latte can hold a cup or more of milk."),
 SW("Chocolate milk, 1 cup", "more added sugar", "Plain milk, 1 cup", "12 g carbs", "Check Added Sugars on the carton.", MICH),
 T("Compare *two milks* at the store by Total Carbohydrate.", "Pick the one that fits."),
], "Send this to someone choosing a milk alternative.", "What milk do you use?", ["drinks", "carbcounting"])

post("drinks", "Build a smoothie that fits", "What's in your cup", [
 H("Your smoothie might have *three fruits and juice*.", "Build it by the numbers.", "berries"),
 S("27 g", "carbs in 1 medium banana", "", FS, "apple"),
 S("21 g", "carbs in 1 cup of blueberries", "", FS, "berries"),
 S("15 g", "carbs in 1 cup of raspberries", "With 8 g of fiber.", FS, "berries"),
 S("17 g", "carbs in 1 cup of plain low-fat yogurt", "", FS, "bowl"),
 P("Skip the juice base", "Water, milk or unsweetened alternatives add less than juice."),
 P("One fruit, plus protein", "A cup of berries with yogurt is about 32 g with protein."),
 T("Build your next smoothie with *one fruit* and yogurt.", "Use water or milk as the base."),
], "Send this to your smoothie friend.", "What goes in your smoothie?", ["drinks", "smoothies"])

post("drinks", "A day of drinks", "What's in your cup", [
 H("Your drinks today might add up to *more than lunch*.", "A typical day, added up.", "drink"),
 S("26 g", "carbs in 1 cup of orange juice at breakfast", "", US, "drink"),
 S("39 g", "carbs in a 12-ounce cola at lunch", "", US, "drink"),
 S("23 g", "carbs in 1 cup of sweet tea in the afternoon", "", FS, "drink"),
 P("The total", "About 88 g from three drinks, before any food."),
 P("Swap one, not all", "Replacing one sweet drink with water or unsweet tea saves 23 to 39 g."),
 LN("Drinks count *too*.", "They just go down faster."),
 T("Swap *one sweet drink* today for water or unsweet tea.", "Notice how you feel."),
], "Send this to someone who sips sweet drinks all day.", "Which drink would you swap first?", ["drinks", "carbcounting"])
