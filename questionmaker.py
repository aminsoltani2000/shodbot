import json
from config import txtfile

class Question:


    def make_question(self,filepath = txtfile):
        list_of_questions = []
        question_dict = {}


        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)


        for question in data:
            question_dict["question"] = question["question"]
            question_dict["option1"] = question["option1"]
            question_dict["option2"] = question["option2"]
            question_dict["option3"] = question["option3"]
            question_dict["option4"] = question["option4"]
            question_dict["correct_option"] = question["correct_answer"]
            list_of_questions.append(question_dict.copy())

        return list_of_questions


if __name__ == "__main__":
    q = Question()
    print(q.make_question())

