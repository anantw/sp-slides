from lib import *

# ================================================================ CRAZY (surprising facts)
post("crazy", "Pretzels vs chips", "Wait, really?", [
 H("Pretzels have *more carbs* than potato chips.", "Ounce for ounce.", "box"),
 S("23 g", "carbs in 1 ounce of hard pretzels", "", FS, "box"),
 S("14 g", "carbs in 1 ounce of potato chips", "", FS, "box"),
 P("Why people think otherwise", "Pretzels are low in fat, so they feel lighter. Carbs tell a different story."),
 S("80 g", "carbs in 1 medium soft pretzel", "That is more than five slices of bread.", FS, "bread"),
 P("What it means", "Neither is off the table. Portion is what counts."),
 P("Pair either one", "A small portion with cheese or hummus goes further."),
 T("Read the *Total Carbohydrate* on your favorite snack.", "Was it what you expected?"),
], "Send this to the friend who calls pretzels the light snack.", "Did this surprise you?", ["foodfacts", "snackideas"])

post("crazy", "Grape juice vs soda", "Wait, really?", [
 H("A cup of grape juice nearly matches *a can of soda*.", "", "drink"),
 S("38 g", "carbs in 1 cup of grape juice", "That is 8 ounces.", FS, "drink"),
 S("39 g", "carbs in a 12-ounce can of cola", "That is 12 ounces.", US, "drink"),
 P("Ounce for ounce", "The grape juice packs more carbs into a smaller glass."),
 P("Juice still has nutrients", "Vitamins, yes. But the carbs count the same."),
 P("Whole grapes are different", "Chewing and fiber slow things down."),
 SW("Grape juice, 1 cup", "38 g carbs", "½ cup grapes + cheese", "about 14 g", "Snack instead of sip.", FS),
 T("Check the juice in your fridge: *carbs per cup*.", "Compare it to soda."),
], "Send this to someone who thinks juice is lighter than soda.", "Were you surprised?", ["foodfacts", "drinks"])

post("crazy", "Restaurant pasta portion", "Wait, really?", [
 H("One restaurant pasta plate can equal *nine slices of bread*.", "", "bowl"),
 S("43 g", "carbs in 1 cup of cooked spaghetti", "", US, "bowl"),
 P("Restaurant plates are big", "A plate can hold about three cups of pasta."),
 P("Do the math", "Three cups is about 130 g, close to nine or ten slices of bread."),
 S("13 g", "carbs in 1 slice of bread", "", FS, "bread"),
 P("Bread basket on top", "The bread before the pasta adds more."),
 P("Box half", "Ask for a to-go box when the food arrives."),
 T("Next pasta dinner, *box half* right away.", "It tastes great tomorrow."),
], "Send this to your pasta friend.", "Did you guess nine slices?", ["foodfacts", "eatingout"])

post("crazy", "Honey vs sugar", "Wait, really?", [
 H("Honey has *more carbs* per spoon than table sugar.", "", "cup"),
 S("17 g", "carbs in 1 tablespoon of honey", "", US),
 S("12.5 g", "carbs in 1 tablespoon of sugar", "", US),
 P("Why", "Honey is denser, so a spoonful weighs more."),
 P("It is still added sugar", "On labels, honey counts as added sugar."),
 P("Enjoy it measured", "A teaspoon of honey is about 6 g."),
 S("6 g", "carbs in 1 teaspoon of honey", "", FS),
 T("Use a *measuring teaspoon* for honey this week.", "See how much you used before."),
], "Send this to the honey-in-tea friend.", "Honey or sugar in your tea?", ["foodfacts", "sweeteners"])

post("crazy", "Fruit yogurt vs plain", "Wait, really?", [
 H("Fruit yogurt can have *more carbs* than a can of soda.", "", "bowl"),
 S("47 g", "carbs in 1 cup of low-fat fruit yogurt", "", FS, "bowl"),
 S("39 g", "carbs in a 12-ounce can of cola", "", US, "drink"),
 S("17 g", "carbs in 1 cup of plain low-fat yogurt", "", FS, "bowl"),
 P("Most of the difference", "The fruit preparation at the bottom is sweetened."),
 P("Yogurt is still a good base", "Protein and calcium. Choose plain and add fruit."),
 L("added", "Check Added Sugars", "It shows exactly how much was added."),
 T("Compare a *plain and a fruit yogurt* at the store.", "Read Added Sugars."),
], "Send this to your yogurt-for-breakfast friend.", "Did you expect that?", ["foodfacts", "breakfastideas"])

post("crazy", "Granola is dense", "Wait, really?", [
 H("½ cup of granola beats 1 cup of oatmeal *on carbs*.", "", "bowl"),
 S("40 g", "carbs in ½ cup of regular granola", "", FS, "bowl"),
 S("28 g", "carbs in 1 cup of cooked oatmeal", "", US, "bowl"),
 P("Why", "Granola is baked with sweeteners and oil, so it packs tight."),
 P("Use it as a topping", "Two tablespoons on yogurt adds crunch."),
 L("serving", "Check the serving", "Granola servings are often ¼ or ⅓ cup."),
 P("Measure once", "Pour your usual amount into a measuring cup."),
 T("Use granola as a *topping*, not the bowl.", "Two tablespoons is plenty for crunch."),
], "Send this to the granola fan.", "Granola or oatmeal?", ["foodfacts", "breakfastideas"])

post("crazy", "Large potato surprise", "Wait, really?", [
 H("A large baked potato has the carbs of *five slices of bread*.", "", "plate"),
 S("63 g", "carbs in 1 large baked potato", "", US, "plate"),
 S("13 g", "carbs in 1 slice of bread", "", FS, "bread"),
 S("37 g", "carbs in 1 medium baked potato", "", US, "plate"),
 P("Size matters", "Restaurant potatoes are often the large ones."),
 P("Keep the skin", "That's where much of the fiber is."),
 P("Share it", "Half a large potato is close to a medium one."),
 T("Next time, *share the big potato*.", "Add a vegetable side."),
], "Send this to the baked potato lover.", "Did you guess five slices?", ["foodfacts", "potatoes"])

# ================================================================ VERSUS
post("versus", "Brown vs white rice", "This or that", [
 H("Brown rice vs white rice: the *real difference*.", "Spoiler: it's not the carbs.", "bowl"),
 S("45 g", "carbs in 1 cup of white rice", "", US, "bowl"),
 S("46 g", "carbs in 1 cup of brown rice", "", US, "bowl"),
 S("3.5 g", "fiber in brown rice vs 0.6 g in white", "Per cup cooked.", US),
 P("So which?", "Brown rice brings more fiber and nutrients. The portion is still the main thing."),
 P("Try mixing", "Half brown, half white is an easy start."),
 P("Or try quinoa", "About 39 g carbs and 5 g fiber per cup."),
 T("Try *half brown, half white* rice this week.", "Same portion."),
], "Send this to someone choosing rice.", "Brown or white?", ["thisorthat", "rice"])

post("versus", "Sweet potato vs white potato", "This or that", [
 H("Sweet potato vs white potato: *the numbers*.", "", "plate"),
 S("24 g", "carbs in 1 medium sweet potato", "", US, "plate"),
 S("37 g", "carbs in 1 medium white potato", "", US, "plate"),
 S("3.8 g", "fiber in each", "About the same.", US),
 P("Size is the big factor", "Sweet potatoes are often smaller, so a medium one is lower."),
 P("Toppings matter", "Brown sugar and marshmallows change the sweet potato a lot."),
 P("Enjoy both", "Pick the one you love and watch the size."),
 T("Pick a *medium* potato of either kind.", "Keep the skin."),
], "Send this to the potato debate in your house.", "Sweet or white potato?", ["thisorthat", "potatoes"])

post("versus", "Apple vs banana", "This or that", [
 H("Apple vs banana: which is the *lighter snack*?", "", "apple"),
 S("19 g", "carbs in 1 medium apple", "With 3.3 g fiber.", FS, "apple"),
 S("27 g", "carbs in 1 medium banana", "With 3.1 g fiber.", FS, "apple"),
 S("26 g", "carbs in 1 pear", "With about 5 g fiber.", FS, "apple"),
 P("Both fit", "A banana is about two carb choices. An apple is a little over one."),
 P("Half a banana", "Slice half into yogurt and save the rest."),
 P("Pair them", "Peanut butter on either makes it a snack that lasts."),
 T("Pair your next fruit with *a protein*.", "Peanut butter, cheese or yogurt."),
], "Send this to your fruit-for-snack friend.", "Apple or banana?", ["thisorthat", "fruit"])

post("versus", "Thin vs thick crust", "This or that", [
 H("Thin crust vs thick crust: *8 g per slice*.", "", "plate"),
 S("22 g", "carbs in a thin crust cheese slice", "", FS, "plate"),
 S("30 g", "carbs in a thick crust cheese slice", "", FS, "plate"),
 P("It adds up", "Three slices: about 66 g thin vs 90 g thick."),
 P("Toppings", "Vegetables add flavor without many carbs."),
 P("Side salad", "A salad first makes two slices feel like enough."),
 S("26 g", "carbs in a regular crust slice", "", FS, "plate"),
 T("Next pizza, order *thin crust* and a salad.", "Two slices, then decide."),
], "Send this to your pizza crew.", "Thin or thick?", ["thisorthat", "pizzanight"])

post("versus", "Popcorn vs chips", "This or that", [
 H("3 cups of popcorn vs 1 ounce of chips: *which fills more*?", "", "bowl"),
 S("19 g", "carbs in 3 cups of air-popped popcorn", "With nearly 4 g of fiber.", US, "bowl"),
 S("14 g", "carbs in 1 ounce of potato chips", "About 15 to 20 chips.", FS, "box"),
 P("Volume wins", "Three cups of popcorn is a big bowl. An ounce of chips is a small handful."),
 P("Fiber helps", "Popcorn is a whole grain."),
 P("Watch the toppings", "Butter and caramel change popcorn a lot."),
 P("Either can fit", "Choose the one you enjoy, in a bowl."),
 T("Try *3 cups of popcorn* as your next snack.", "See how full you feel."),
], "Send this to your snack buddy.", "Popcorn or chips?", ["thisorthat", "snackideas"])

post("versus", "Corn vs flour tortilla", "This or that", [
 H("Corn tortilla vs flour tortilla: *the honest comparison*.", "", "bread"),
 S("11 g", "carbs in a 6-inch corn tortilla", "", TAMU, "bread"),
 P("Flour tortillas vary", "Small ones can be close to corn. Large burrito ones can be several times more."),
 L("serving", "Check the package", "Tortilla labels list the size and carbs per tortilla."),
 P("Corn has whole grain", "Corn tortillas are usually made from whole corn."),
 P("Count your tortillas", "Two small tortillas with lots of filling is a solid taco plate."),
 SW("1 large flour burrito wrap", "often 40 g or more", "2 small corn tortillas", "22 g carbs", "Check your package.", TAMU),
 T("Check your tortilla package for *carbs per tortilla*.", "Then count your tacos."),
], "Send this to your taco crew.", "Corn or flour?", ["thisorthat", "mexicanfood"])

# ================================================================ RELATABLE
post("relatable", "Just one bite", "Relatable", [
 H("\"Just one bite\" said *eight bites ago*.", "We have all been there.", "box"),
 P("It's normal", "Food is designed to be hard to stop eating."),
 P("Plate it", "Decide the amount before you start."),
 P("Sit down", "Eating standing up at the counter doesn't feel like eating."),
 P("Put it away", "Close the bag, put it back, then eat."),
 P("Move on", "One snack is one snack. The next meal is a fresh start."),
 S("14 g", "carbs in 1 ounce of chips", "That's about 15 to 20 chips.", FS, "box"),
 T("Next snack, *put it on a plate* first.", "Close the bag."),
], "Send this to your snacking twin.", "What snack gets you every time?", ["relatable", "mindfuleating"])

post("relatable", "The holiday food pusher", "Relatable", [
 H("When your aunt says *\"one more plate won't hurt\"*.", "Lines you can use.", "plate"),
 P("\"It was so good, I'm full\"", "A compliment ends the conversation."),
 P("\"Can I take some home?\"", "Everyone loves sending leftovers."),
 P("\"I'll have some later\"", "Later may never come."),
 P("Keep a drink in hand", "A full hand is a natural pause."),
 P("Be kind and clear", "One sentence is enough. No long explanations."),
 LN("You can love the cook and *still say no*.", ""),
 T("Pick *one line* to use at your next family meal.", "Practice it once."),
], "Send this to someone with a food-pusher relative.", "What does your family say?", ["relatable", "holidayeating"])

post("relatable", "Grocery shopping hungry", "Relatable", [
 H("Grocery shopping hungry means a *cart full of snacks*.", "", "box"),
 P("Eat first", "A snack before shopping changes the cart."),
 P("Bring a list", "Stick to it. Add one fun item if you want."),
 P("Skip the checkout candy", "It's placed right where you wait."),
 P("Online order", "Ordering online removes impulse buys."),
 P("Store brands", "Save money and read the same label."),
 L("carbs", "Read one label", "Compare two snacks by Total Carbohydrate."),
 T("Eat a *snack before* your next grocery trip.", "Then shop the list."),
], "Send this to your grocery buddy.", "What ends up in your cart when you're hungry?", ["relatable", "groceryshopping"])

post("relatable", "The office donut box", "Relatable", [
 H("Someone brought *donuts* to the office again.", "A plan for the box.", "box"),
 P("Decide before you see it", "Have a rule: half a donut or none."),
 P("Take half", "Someone always cuts them."),
 P("Pair it", "Have it with coffee and your packed protein."),
 P("Walk past", "Take a different route to your desk."),
 P("Bring the alternative", "Fruit or a veggie tray next time."),
 P("Enjoy it if you choose it", "A planned half donut is just part of the day."),
 T("Decide your *donut rule* today.", "Half, whole or none."),
], "Send this to your work friend.", "Do you take the donut?", ["relatable", "worklife"])

# ================================================================ CLAIMS (label claims)
post("claims", "Front of the box claims", "Claim check", [
 H("The front of the box is an ad. *The back is facts*.", "", "box"),
 P("Made with whole grains", "Can mean only a small amount of whole grain. Check the ingredients."),
 P("Natural", "No formal FDA definition for most foods."),
 P("Low fat", "Fat is reduced. Sugar and carbs can still be high."),
 P("Multigrain", "Several grains, not always whole grains."),
 L("carbs", "Go to Total Carbohydrate", "That's the number for carb counting."),
 L("fiber", "Then Dietary Fiber", "Real whole grain products usually have more fiber."),
 T("Flip *one box* in your pantry and compare front vs back.", "What did the front leave out?"),
], "Send this to someone who trusts the front of the box.", "Which claim fooled you before?", ["labelclaims", "nutritionlabel"])

post("claims", "No added sugar decoded", "Claim check", [
 H("\"No added sugar\" can still mean *lots of sugar*.", "", "label"),
 P("What it means", "No sugar or sugar-containing ingredient was added during processing."),
 P("Natural sugar still counts", "Fruit, milk and juice concentrates have their own sugar."),
 S("29 g", "carbs in 1 cup of apple juice with no added sugar", "", FS, "drink"),
 L("sugars", "Total Sugars", "Natural sugar = Total Sugars minus Added Sugars."),
 L("carbs", "Total Carbohydrate", "Counts every carb in the serving."),
 P("Useful, but not the whole story", "It's a good sign. Then check the totals."),
 T("Find a *no added sugar* product and read Total Carbohydrate.", ""),
], "Send this to someone who buys no-sugar-added juice.", "Were you surprised?", ["labelclaims", "nutritionlabel"])

post("claims", "Low fat trap", "Claim check", [
 H("Low fat yogurt can still have *47 g of carbs*.", "", "bowl"),
 S("47 g", "carbs in 1 cup of low-fat fruit yogurt", "", FS, "bowl"),
 S("17 g", "carbs in 1 cup of plain low-fat yogurt", "", FS, "bowl"),
 P("Why it happens", "When fat comes out, sugar often goes in for taste."),
 L("added", "Check Added Sugars", "Low fat and high added sugar can share the same cup."),
 P("Fat isn't the only number", "For carb counting, Total Carbohydrate matters most."),
 P("Plain is a good start", "Add your own fruit."),
 T("Compare a *low-fat* and *plain* yogurt label this week.", ""),
], "Send this to your yogurt friend.", "Do you buy low fat?", ["labelclaims", "smartswap"])

post("claims", "Keto and low carb labels", "Claim check", [
 H("*Keto* on the package is not a nutrition fact.", "", "box"),
 P("No legal definition", "Keto and low carb claims on packages aren't defined by the FDA."),
 P("Net carbs is a brand idea", "The label shows Total Carbohydrate. Net carbs math varies by brand."),
 P("Sugar alcohols", "They still have some carbs and can upset digestion in larger amounts."),
 L("carbs", "Read Total Carbohydrate", "Then look at fiber and sugar alcohols listed under it."),
 L("serving", "Check the serving", "Small servings can make numbers look tiny."),
 P("Compare the price", "Specialty products often cost much more."),
 T("Read the *Total Carbohydrate* on a keto product.", "Ignore the net carbs badge."),
], "Send this to someone buying keto snacks.", "Have you tried keto snacks?", ["labelclaims", "nutritionlabel"])

# ================================================================ APP
post("app", "How Sopiva reads a label", "Inside Sopiva", [
 H("Scan a label. See the *portion that fits you*.", "How Sopiva works.", "phone"),
 P("Three ways in", "Scan a barcode, snap the nutrition label, or type it in."),
 P("You set the targets", "Choose your own carb target for each meal and snack."),
 A("Good for you at ½ cup", "Sopiva shows how a portion fits your breakfast target.", "good", "Sample oat cereal", "½ cup"),
 P("It grades the fit, not the food", "The grade is about your portion and your target. Never the product or the brand."),
 P("Label facts as flags", "A label check lists what stands out, like added sugars."),
 P("Private by design", "Your personal data stays on your phone."),
 T("When Sopiva launches, *scan one item* in your pantry.", "Start with breakfast."),
], "Send this to someone who reads every label.", "What would you scan first?", ["sopiva", "foodscanner"])

post("app", "Same cereal, different portions", "Inside Sopiva", [
 H("Same cereal: *Good at ½ cup*, Fair at 1 cup.", "", "phone"),
 P("Portion changes the answer", "Sopiva checks the portion you plan to eat against your target."),
 L("serving", "The box serving is one size", "Your bowl is another. Sopiva works with yours."),
 A("Good for you at ½ cup", "A smaller pour fits your breakfast target.", "good", "Sample granola", "½ cup"),
 A("Fair for you at 1 cup", "The bigger pour goes past it.", "fair", "Sample granola", "1 cup"),
 S("40 g", "carbs in ½ cup of regular granola", "Granola packs tight.", FS, "bowl"),
 P("Then pour that amount", "A portion guide tells you how much fits."),
 T("Measure your usual cereal pour *once* this week.", "Sopiva will do the math after launch."),
], "Send this to your cereal-loving friend.", "How big is your usual pour?", ["sopiva", "breakfastideas"])

post("app", "Alternatives for you", "Inside Sopiva", [
 H("When a food doesn't fit, Sopiva shows *alternatives for you*.", "", "phone"),
 P("Not a no", "A low fit grade means this portion is past your target, not that the food is off limits."),
 P("Try a smaller portion", "The portion guide shows how much fits."),
 P("Or see alternatives", "Sopiva suggests other options that fit your targets."),
 A("Fair for you at 1 cup", "See a smaller portion or alternatives.", "fair", "Sample fruit yogurt", "1 cup"),
 S("17 g", "carbs in 1 cup of plain low-fat yogurt", "Fruit yogurt has about 47 g.", FS, "bowl"),
 P("You decide", "The app gives information. The choice is yours."),
 T("Next shop, compare *two versions* of a food you buy.", "Plain and flavored."),
], "Send this to someone who wants options, not rules.", "What food would you want alternatives for?", ["sopiva", "smartswap"])

post("app", "Shopping for someone else", "Inside Sopiva", [
 H("Shopping for a parent with diabetes? Sopiva has *two profiles*.", "", "phone"),
 P("One for you", "Your own carb targets and foods you don't eat."),
 P("One for them", "Their targets, checked while you shop."),
 P("Foods they don't eat", "Flagged straight from the label."),
 A("Good for you at 1 slice", "Checked against their lunch target.", "good", "Sample whole wheat bread", "1 slice"),
 P("Works offline", "Scan in stores with weak signal."),
 P("Share with the care team", "Export a sheet when it helps the conversation."),
 T("Send this to someone who *shops for a parent*.", ""),
], "Send this to a caregiver you know.", "Who do you shop for?", ["sopiva", "caregiver"])

post("app", "Leaves and a garden", "Inside Sopiva", [
 H("Every label check earns a *leaf*. Ten leaves grow a tree.", "", "phone"),
 P("Small habit, visible progress", "Each check you do earns a leaf."),
 P("Ten leaves, one tree", "Your garden grows as you scan."),
 P("A log for today", "See what you checked, even offline."),
 P("Miss a day? No problem", "Your garden is still there tomorrow."),
 A("Good for you at ¾ cup", "One more leaf for your garden.", "good", "Sample bran flakes", "¾ cup"),
 P("Private by design", "Your personal data stays on your phone."),
 T("Pick the *first food* you would scan.", "Tell us in the comments."),
], "Send this to someone who likes a little motivation.", "What would you scan first?", ["sopiva", "habits"])
