from boots_ai_agent.functions.get_files_info_ch2_l3_corrections import get_files_info


def test() -> None:
    result = get_files_info("calculator", ".")
    print("Result for current directory:")
    print(result)
    print("")

    result = get_files_info("calculator", "/bin")
    print("Result for '/bin' directory:")
    print(result)
    print("")

    result = get_files_info("calculator", "../")
    print("Result for '../' directory:")
    print(result)
    print("")

    result = get_files_info("calculator", "main.py")
    print("Result for 'main.py':")
    print(result)


if __name__ == "__main__":
    test()
    
''' 
    ^ Guard ^ statement prevents `test_get_files_info.py` from being executed when it is imported by any other module.
    Ensures that `test` function is only called (`test()`) when `test_get_files_info.py` is run as the "__MAIN__" code body.
    {`__name__` == the module's name object;
        for the entry-point file `__name__` == `"__main__"`;
        for `import xyz`, `__name__` == `"xyz"`}
'''