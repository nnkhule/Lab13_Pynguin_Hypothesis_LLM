#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_77 = calc_.letter_grade(score=50.84)
    assert var_77 == "F"


def test_1():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-224.14)


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores={613.83})


def test_3():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation={False})
    assert var_0 == 0


def test_4():
    var_0 = True
    var_103 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_103 == 5


def test_5():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=157.03,
            credits=3100,
            has_violation=(
                True,
                "Шалгалт 0-30 хоорондИрц 0-10 хоорондЛаб 0-40 хооронд",
                'U{\x0b/Vc*"',
            ),
        )


def test_6():
    var_0 = True
    var_131 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=False
    )
    assert var_131 == 4
    var_132 = calc_.total_score(
        att=var_131, lab=var_131, quiz1=var_131, quiz2=var_131, exam=var_131
    )
    assert var_132 == 20
    with pytest.raises(ValueError):
        calc_.gpa(scores=[])


def test_7():
    var_0 = False
    var_108 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_108 == 0
    var_109 = calc_.letter_grade(score=var_0)
    assert var_109 == "F"
    var_110 = lambda *args, **kwargs: True
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1903.72, credits=var_110, has_violation=var_110)


def test_8():
    var_0 = True
    var_131 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=False
    )
    assert var_131 == 4
    var_132 = calc_.total_score(
        att=var_131, lab=var_131, quiz1=var_131, quiz2=var_131, exam=var_131
    )
    assert var_132 == 20
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_132, lab=var_0, quiz1=var_132, quiz2=var_131, exam=var_0
        )


def test_9():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x07O_\x9d\xc5")


@pytest.mark.xfail(strict=True)
def test_10():
    var_81 = calc_.gpa(scores=b"\x1e")
    assert var_81 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.gpa(scores=1)


def test_11():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"X\xdb\x7f\xcd\xab\xc3\x04Swl\xdd\x9aW\xc5\xf4ME\x84")


def test_12():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1036.35,
            lab=b",\xcc\xd4g\xca",
            quiz1="<[l'cVJS\nO",
            quiz2=True,
            exam=False,
        )


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"%@\xa5\xa7")


def test_14():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation={False})
    assert var_0 == 0
    var_82 = float
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_0, credits=-2154.86, has_violation=var_82)


def test_15():
    var_0 = calc_.scholarship(gpa_val=0, credits=True, has_violation=None)
    assert var_0 == 0


def test_16():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation={False})
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=-1352,
            quiz1=lambda *args, **kwargs: -502,
            quiz2=var_0,
            exam=var_0,
        )


def test_17():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=3862.89,
            quiz1=("eZz =V\\>it&avb2~7\t,", "Oi3XX'Q_'<Pgn5Zs\\;"),
            quiz2=None,
            exam=None,
        )


def test_18():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation={False})
    assert var_0 == 0
    var_86 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_86 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_86, quiz1=777, quiz2=var_0, exam=var_0)


def test_19():
    var_0 = True
    var_95 = lambda *args, **kwargs: "B,Дүнгүй голч бодох боломжгүй"
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=True, quiz1=var_0, quiz2=-467.02, exam=var_95)


def test_20():
    var_0 = True
    var_127 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=False
    )
    assert var_127 == 4
    var_128 = calc_.scholarship(gpa_val=var_127, credits=var_127, has_violation=set())
    assert var_128 == 50


def test_21():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=-1277.5, quiz2=var_0, exam=var_0)


def test_22():
    var_0 = True
    var_137 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=False
    )
    assert var_137 == 4
    with pytest.raises(ValueError):
        calc_.total_score(att=0, lab=var_0, quiz1=var_137, quiz2=var_0, exam=720)


def test_23():
    var_0 = True
    var_131 = calc_.total_score(att=var_0, lab=var_0, quiz1=False, quiz2=3.8, exam=True)
    assert var_131 == pytest.approx(6.8, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_131, lab=var_131, quiz1=var_131, quiz2=302, exam=var_0
        )


def test_24():
    var_0 = True
    var_176 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=False
    )
    assert var_176 == 4
    var_177 = calc_.scholarship(gpa_val=var_176, credits=var_176, has_violation=set())
    assert var_177 == 50
    var_178 = calc_.scholarship(gpa_val=var_176, credits=var_177, has_violation=[])
    assert var_178 == 100


def test_25():
    var_0 = True
    var_180 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=False
    )
    assert var_180 == 4
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_180, lab=var_180, quiz1=var_180, quiz2=var_180, exam=-1830.79
        )
