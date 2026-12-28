from imppkg.hello import main
from subprocess import run


def test_hello(capsys):
    main()
    output = capsys.readouterr().out
    assert output == "Hello World\n"


def test_hello_cmd():
    result = run(
        ["py", "./src/imppkg/hello.py"], capture_output=True, text=True
    )
    output = result.stdout
    assert output == "Hello World\n"
