import time
import logging
from config import driver_path, url, txtfile
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from questionmaker import Question
from notify import Notification
from correct_option import CorrectOption

logging.basicConfig(level=logging.ERROR, filename='automation.log')

def exception_handler(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logging.error(f"خطا در {func.__name__} رخ داد: {e}")
            return None
    return wrapper


class Automation:
    @exception_handler
    def set_connection(self):
        self.service = Service(executable_path=driver_path)
        self.driver = webdriver.Chrome(service=self.service)
        return self.driver

    @exception_handler
    def login(self):
        driver = self.set_connection()
        if not driver:
            return
        self.driver.get(url)

        wait = WebDriverWait(self.driver, 15)
        phone_input = wait.until(
            EC.visibility_of_element_located((By.NAME, "phone_number"))
        )
        phone_input.send_keys("9901491003")
        phone_input.send_keys(Keys.RETURN)

        code_input = wait.until(
            EC.visibility_of_element_located((By.NAME, "phone_code"))
        )
        sms_code = input("please input code : ")
        code_input.send_keys(sms_code)
        Notification.chat_notify("notice", "please choose your chat first")
        time.sleep(9)


    def create_poll(self):
        # self.login()
        wait = WebDriverWait(self.driver, 15)
        # صبر کن تا المان ضمیمه (attachment) قابل کلیک شود و روی آن کلیک کن
        attachment_element = wait.until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="emoji-dropdown"]/div[1]/div[1]/div[1]/div[3]/div[2]'))
        )
        attachment_element.click()
        print("attachment done successfully")

        # صبر کن تا المان پرسش (poll) قابل کلیک شود و روی آن کلیک کن
        poll_element = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, '//*[@id="emoji-dropdown"]/div[1]/div[1]/div[1]/div[3]/div[2]/div[2]/div[5]/div/div'))
        )
        poll_element.click()
        print("poll clicked successfully")


        quizz_mode = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, '/html/body/app-root/page-container[2]/popup-view/div/div/modal-poll/div[2]/div/div[4]/label[3]/span'))
        )
        quizz_mode.click()
        print("quizz mode done successfully")

        anynomous_off =  wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, '//*[@id="modal-poll"]/div/modal-poll/div[2]/div/div[4]/label[1]/span'))
        )

        anynomous_off.click()
        print("anynomous mode discard successfully")



    def write_question(self, question_dictionary):
        wait = WebDriverWait(self.driver, 15)

        # صبر کن تا المان مربوط به وارد کردن سوال قابل کلیک شود
        question_element = wait.until(
            EC.element_to_be_clickable((By.XPATH,
                                        '/html/body/app-root/page-container[2]/popup-view/div/div/modal-poll/div[1]/div[2]/rb-editable-content/div'))
        )

        question = question_dictionary["question"]


        question_element.send_keys(question)
        question_element.send_keys(Keys.RETURN)
        print("question assigned successfully")


        # صبر کن تا المان مربوط به وارد کردن سوال  کلیک شود
        # text_input1 = wait.until(
        #     EC.element_to_be_clickable((By.XPATH,
        #                                 '/html/body/app-root/page-container[2]/popup-view/div/div/modal-poll/div[2]/div/div[2]/label[1]/div/div/input'))
        # )
        # answers = list()
        # answer1 = answers[0]
        # text_input1.send_keys(answer1)
        # text_input1.send_keys(Keys.RETURN)
        # print("option 1 assigned successfully")


        option_inputs = self.driver.find_elements(
            By.CSS_SELECTOR,
            "div.radio-field-main input.input-field-input"
        )


        # با استفاده از حلقه و تابع zip، به ترتیب روی هر کادر گزینه عمل می‌کنیم
        for i in range(0,4):
            input_field = option_inputs[i]
            input_field.clear()  # پاکسازی کادر (در صورت نیاز)
            input_field.send_keys(question_dictionary[f"option{i+1}"])  # وارد کردن جواب مورد نظر
            print(f"option {i+1} assigned successfully")
            time.sleep(2)
            option_inputs = self.driver.find_elements(
                By.CSS_SELECTOR,
                "div.radio-field-main input.input-field-input"
            )

    def choose_correct_case(self, correct_answer_number):

        try:
            CorrectOption.select_by_js(self.driver, int(correct_answer_number))
            print("correct option selected successfully")
        except:
            print("error in choosing correct answer")

    def send_poll(self):
        wait = WebDriverWait(self.driver, 15)
        send_poll = wait.until(
            EC.element_to_be_clickable((By.XPATH,
                                        '//*[@id="modal-poll"]/div/modal-poll/div[1]/button/div/div'))
        )
        send_poll.click()
        print("poll sent successfully")


    def create_poll_from_file_and_send(self, filepath):
        questions = Question.make_question(filepath)
        self.login()
        for question in questions:
            try:
                self.create_poll()
                self.write_question(question)
                time.sleep(3)
                self.choose_correct_case(question["correct_option"])
                self.send_poll()
                time.sleep(8)
            except:
                continue


    def close_connection(self):
        self.driver.quit()


if __name__ == "__main__":
    shodbot = Automation()
    shodbot.create_poll_from_file_and_send(txtfile)