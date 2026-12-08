def calculator():
    print("ماشین‌حساب ساده")
    print("عملگرهای مجاز: +  -  *  /")
    print("برای خروج، بنویس exit")
    
    while True:
        try:
            expression = input("\nعبارت را وارد کن: ").strip()
            
            if expression.lower() == "exit":
                print("خداحافظ!")
                break
            
            # محاسبه عبارت
            result = eval(expression)
            print(f"نتیجه: {result}")
            
        except ZeroDivisionError:
            print("خطا: تقسیم بر صفر مجاز نیست!")
        except Exception:
            print("خطا: عبارت نامعتبر است. دوباره تلاش کن.")

if __name__ == "__main__":
    calculator()