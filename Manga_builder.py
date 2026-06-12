print("🎬 Manga Scene Builder")

while True:
    scene = input("\nEnter scene number (or type 'stop' to finish): ")

    if scene.lower() == "stop":
        print("\nManga creation finished!")
        break

    character = input("Character name: ")
    emotion = input("Character emotion: ")
    setting = input("Setting: ")
    action = input("Action: ")
    dialogue = input("Dialogue: ")

    print("\n--------------------")
    print("SCENE", scene)
    print("--------------------")
    print("Setting:", setting)
    print("Character:", character)
    print("Emotion:", emotion)
    print("Action:", action)
    print("Dialogue:", dialogue)
