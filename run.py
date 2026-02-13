from nightmarket import app
#checks if run.py is being run directly and not imported as a module
if __name__ == "__main__":
 app.run(debug=True)