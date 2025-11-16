import pandas as pd
from ruleforge import RuleForger

def test_basic_load_and_validate():
    df = pd.read_csv("/home/akash/projects/ruleforge_testing//datasets/spaceship-titanic/train.csv")
    path = "/home/akash/projects/ruleforge_testing/config.json"
    rf = RuleForger(df)
    rf.load_from_config(path)
    rf.validate()  

if __name__ == "__main__":
    test_basic_load_and_validate()
