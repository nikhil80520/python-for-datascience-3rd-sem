def student_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


student_info(name="Raj", age=20, city="Dehradun")
