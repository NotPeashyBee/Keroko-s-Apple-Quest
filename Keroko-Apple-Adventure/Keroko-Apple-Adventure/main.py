"""
Keroko's Apple Adventure
Author: [Your Name]
Description:
A short text adventure where a young girl named Keroko, wearing a froggy raincoat,
tries to get an apple from a tall tree. Choices matter, and there are a few endings!
"""

import time


def slow_print(text, delay=0.02):
  """Prints text slowly for story effect."""
  for char in text:
    print(char, end='', flush=True)
    time.sleep(delay)
  print()


def prompt_choice(options):
  """Prompts user until they enter a valid option (by number or text)."""
  while True:
    choice = input("> ").strip().lower()
    for key, value in options.items():
      if choice == key or choice == value.lower():
        return key
    slow_print(
        "Keroko tilts her head... maybe try typing one of the choices again?")


def start():
  slow_print("The rain gently patters on your froggy hood.")
  slow_print(
      "You are Keroko, a young girl in a bright green raincoat with little frog eyes on top."
  )
  slow_print("In front of you stands the tallest apple tree you've ever seen.")
  slow_print("A shiny red apple hangs just out of reach...")
  slow_print("What will you do first?")

  options = {"1": "Jump for it", "2": "Look around", "3": "Call for help"}
  for k, v in options.items():
    print(f"{k}. {v}")
  choice = prompt_choice(options)

  if choice == "1":
    jump_for_it()
  elif choice == "2":
    look_around()
  else:
    call_for_help()


def jump_for_it():
  slow_print("You bend your knees and leap! ...and... miss by a few inches.")
  slow_print("The apple swings teasingly in the breeze.")
  slow_print("Do you want to try again or do something else?")
  options = {"1": "Try again", "2": "Look around", "3": "Give up"}
  for k, v in options.items():
    print(f"{k}. {v}")
  choice = prompt_choice(options)

  if choice == "1":
    slow_print("You jump again, and again... your boots splash in the mud.")
    slow_print(
        "Now you're covered in rainwater, but at least the frogs nearby are cheering!"
    )
    slow_print("You laugh and decide to try another plan.")
    look_around()
  elif choice == "2":
    look_around()
  else:
    slow_print(
        "Keroko sighs and walks home. The apple remains on the tree... waiting."
    )
    slow_print("THE END — The 'Wet and Weary' ending 🍃")


def look_around():
  slow_print("You glance around the rainy orchard.")
  slow_print(
      "There’s a stick on the ground, a puddle full of tadpoles, and an old wooden ladder."
  )
  slow_print("What will you pick?")

  options = {
      "1": "Pick up the stick",
      "2": "Inspect the ladder",
      "3": "Play with the tadpoles"
  }
  for k, v in options.items():
    print(f"{k}. {v}")
  choice = prompt_choice(options)

  if choice == "1":
    stick_path()
  elif choice == "2":
    ladder_path()
  else:
    tadpole_path()


def call_for_help():
  slow_print("You cup your hands and call out, 'Hellooooo?'")
  slow_print("A croak answers you. It's a big frog sitting on a nearby rock.")
  slow_print("The frog looks wise. Maybe... too wise.")
  slow_print("'Ribbit... you seek the apple, yes?' it croaks.")
  slow_print("Do you talk to the frog or ignore it?")

  options = {"1": "Talk to the frog", "2": "Ignore the frog"}
  for k, v in options.items():
    print(f"{k}. {v}")
  choice = prompt_choice(options)

  if choice == "1":
    slow_print("The frog nods sagely and hops toward the tree.")
    slow_print(
        "It croaks loudly — and suddenly, a bunch of frogs appear and form a ladder!"
    )
    slow_print("You climb the frog-ladder and grab the apple.")
    slow_print("You bow to the frog king. He croaks in approval.")
    slow_print("THE END — The 'Frog Friendship' ending 🐸🍎")
  else:
    slow_print(
        "You ignore the frog. It seems offended and hops away dramatically.")
    slow_print("Now you’re alone in the rain again.")
    look_around()


def stick_path():
  slow_print("You pick up the stick. It’s long enough to poke the apple!")
  slow_print("You stretch it out and poke the branch... the apple wobbles...")
  slow_print("Do you keep poking or try to catch it in your hands?")

  options = {"1": "Keep poking", "2": "Get ready to catch it"}
  for k, v in options.items():
    print(f"{k}. {v}")
  choice = prompt_choice(options)

  if choice == "1":
    slow_print(
        "You poke too hard! The apple falls... and splashes into a puddle.")
    slow_print("You giggle, pick it up, and take a bite. It's still tasty!")
    slow_print("THE END — The 'Splashy Apple' ending 🍎💦")
  else:
    slow_print("You ready your hands... poke once... twice...")
    slow_print("The apple drops perfectly into your palms!")
    slow_print("You grin — success at last.")
    slow_print("THE END — The 'Perfect Catch' ending 🌈🍎")


def ladder_path():
  slow_print("The old ladder creaks but might still work.")
  slow_print("Do you climb it carefully or test it first?")

  options = {"1": "Climb it carefully", "2": "Test it first"}
  for k, v in options.items():
    print(f"{k}. {v}")
  choice = prompt_choice(options)

  if choice == "1":
    slow_print("Step by step... the ladder holds! You reach the apple easily.")
    slow_print("You pick it gently and smile.")
    slow_print("THE END — The 'Careful Climber' ending 🍏✨")
  else:
    slow_print("You shake the ladder — crack! It breaks in half!")
    slow_print("You sigh and decide to find another way.")
    look_around()


def tadpole_path():
  slow_print("You squat down by the puddle and watch the tiny tadpoles swim.")
  slow_print(
      "They wiggle and dance. You giggle, momentarily forgetting the apple.")
  slow_print("One jumps — SPLASH! — right onto your sleeve.")
  slow_print("It feels like a little friend joined you.")
  slow_print("Maybe you don’t need that apple after all.")
  slow_print("THE END — The 'Tadpole Companion' ending 🐸❤️")


if __name__ == "__main__":
  slow_print("~*~ Keroko’s Apple Adventure ~*~")
  slow_print("Press Enter to begin your story.")
  input()
  start()
