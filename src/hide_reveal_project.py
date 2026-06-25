from stegano import lsb

def hide_text(path, text, file_name):
    save_path = rf'./images/{file_name}.png'
    secret_img = lsb.hide(path, text)
    secret_img.save(save_path)

def reveal_text(path):
    try:
        message = lsb.reveal(path)
        return message
    except Exception:
        return "Not Text"


if __name__ == "__main__":
    path = input(r"Enter Your Path: ")
    msg = reveal_text(path)
    print(msg)

