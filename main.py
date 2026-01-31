from data_parser import HealthDataParser

def run():
    data_parser = HealthDataParser()
    list_items = data_parser.get_highest_stepcount()

    i = 1
    for item in list_items:
        print(f"{i}. {item}")
        i += 1

if __name__ == "__main__":
    run()