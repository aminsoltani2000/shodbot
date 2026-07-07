from selenium.webdriver.common.by import By



class CorrectOption:
    def correct_option_detection(self, question: dict) -> int:
        return


    @staticmethod
    def select_option_by_index( instance, index):
        radio_buttons = instance.find_elements(By.CSS_SELECTOR, "input[type='radio']")
        """انتخاب گزینه با استفاده از شماره‌ی ایندکس (از صفر شروع می‌شود)"""
        if index < len(radio_buttons):
            instance.execute_script("arguments[0].click();", radio_buttons[index])
            print(f"گزینه‌ی {index + 1} انتخاب شد")
        else:
            print("ایندکس خارج از محدوده است")


    @staticmethod
    def select_option_by_text( instance, option_text):
        text_inputs = instance.find_elements(By.CSS_SELECTOR, "div.input-field input[type='text']")
        radio_buttons = instance.find_elements(By.CSS_SELECTOR, "input[type='radio']")
        """انتخاب گزینه با استفاده از متن گزینه"""
        for i, text_input in enumerate(text_inputs):
            input_value = text_input.get_attribute("value")
            if option_text in input_value:
                instance.execute_script("arguments[0].click();", radio_buttons[i])
                print(f"گزینه با متن '{option_text}' انتخاب شد")
                return
        print(f"گزینه با متن '{option_text}' یافت نشد")

    @staticmethod
    def select_by_js(instance,option_number):
        """انتخاب گزینه با استفاده از جاوااسکریپت با شماره گزینه (از 1 شروع می‌شود)"""
        script = f"""
        var radioButtons = document.querySelectorAll('input[type="radio"]');
        if ({option_number - 1} < radioButtons.length) {{
            radioButtons[{option_number - 1}].click();
            return true;
        }}
        return false;
        """
        result = instance.execute_script(script)
        if result:
            print(f"گزینه {option_number} با موفقیت انتخاب شد")
        else:
            print(f"گزینه {option_number} یافت نشد")
