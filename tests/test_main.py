from openalgotrader.main import main

def test_main(capsys):
    main()
    captured = capsys.readouterr()
    assert "Welcome to OpenAlgoTrader" in captured.out
