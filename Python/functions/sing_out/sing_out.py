queue = [("Annie", "Dancing Queen"), ("Allen", "Country Roads")]

def show_queue(queue):
  print()
  print("Current Queue")
  print()
  for singer, song in queue:
    print(f"{singer} - {song}")

  print()
  print("Options:  add / remove / quit")
  return input("> ")

# Function stubs go here
def prompt_for_singer():
  singer = input("Enter name of singer: ").title().strip()
  song = input("Enter name of song: ").title().strip()

  return (singer, song)

def prompt_for_remove():
  return input("Enter name of the singer you wish to remove: ").strip().title()

def add_singer(queue):
  new_singer = prompt_for_singer()
  queue.append(new_singer)
  added_singer, added_song = new_singer
  print(f"Added singer {added_singer} with song {added_song}")

def remove_singer(queue): 
  remove_name = prompt_for_remove()
  for singer in queue:
    print(f"remove name: {remove_name}")
    print(f"current singer: {singer}")
    if remove_name == singer[0]:    
      queue.remove(singer)
      print(f"{remove_name} has been removed from the queue.")
      return
  print(f"Could not find {remove_name} in queue list.")  

def run_app(queue):
    print("=" * 44)
    print("Welcome to Sing Out: A Karaoke Queue Manager")
    print("=" * 44)

    is_running = True 

    while is_running:
      command = show_queue(queue)
 

      if command == "quit": 
        is_running = False
        print("The queue is closed. Good night!")
      # your commands go here 
      elif command == "add": 
        add_singer(queue)
      elif command == "remove":
        remove_singer(queue)
      else: 
        print(f"Sorry, I don't know the command '{command}'")

run_app(queue)
