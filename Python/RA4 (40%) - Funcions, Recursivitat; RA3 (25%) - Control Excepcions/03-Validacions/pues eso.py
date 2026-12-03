#assertion error upon entering value out of range
def pe1():
    var = int(input("numerillo y tal: "))
    assert var > 0, "solo positivos tho"

#"rise" triggers a specific error
#assertion error is now replaced by "except", no errors will occur anymore
#if "except" has a specific error assigned to it, it will only trigger if that specific error would occur
#other errors will finish the process (basically parries and ripostes an error)
#"finally" will always happen
def pe2():
    try:
        var = int(input("numerillo y tal: "))
        assert var > 0, "solo positivos tho"
        if var == 5:
            #trigger an error willingly
            raise ZeroDivisionError("nu uh")
    #so this prevents ValueError but not AssertionError
    except ValueError:
        print("va a ser que no (ValueError)")
    except AssertionError:
        print("va a ser que no (AssertionError)")
    except ZeroDivisionError as e:
        print(e)
        print("va a ser que no (el resto de errores ig)")
    finally:
        print("y ya estaría")

if input("pe1?") == "":
    pe1()
if input("pe2?") == "":
    pe2()