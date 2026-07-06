from app import create_app

app= create_app()

if __name__ == "__main__":
    app.run(debug=True)

print("1")

from app import create_app

print("2")

app = create_app()

print("3")

if __name__ == "__main__":
    print("4")
    app.run(debug=True)