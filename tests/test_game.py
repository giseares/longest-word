# tests/test_game.py
from longest_word.game import Game
import string


class TestGame:
    def test_game_initialization(self):
            # setup
            new_game = Game()
            #“Poneme el objeto en un estado inicial para probarlo”.

            # exercise
            grid = new_game.grid
            #“Dame la grilla que Game crea automáticamente al inicializarse”.

            # verify
            assert isinstance(grid, list)
            # La grilla debe ser una lista, no una string, ni un dict, ni un map raro.
            assert len(grid) == 9
            #El juego debería crear una grilla de 9 letras. Si mañana lo cambiás y produce 12, el test te avisa.
            for letter in grid:
                assert letter in string.ascii_uppercase
                #Revisa cada elemento.
                
#“Cuando creo un Game(), espero que genere una grilla de exactamente 9 letras mayúsculas del alfabeto inglés.”
# dos
    def test_empty_word_is_invalid(self):
        # setup
        new_game = Game()
        # verify
        assert new_game.is_valid('') is False


    def test_is_valid(self):
        # setup
        new_game = Game()
        test_grid = 'KWEUEAKRZ'
        test_word = 'EUREKA'
        # exercise
        new_game.grid = list(test_grid) # Force the grid to a test case
        # verify
        assert new_game.is_valid(test_word) is True
        # teardown
        assert new_game.grid == list(test_grid) # Make sure the grid remained untouched

    def test_is_invalid(self):
        # setup
        new_game = Game()
        test_grid = 'KWEUEAKRZ'
        test_word = 'SANDWICH'
        # exercise
        new_game.grid = list(test_grid) # Force the grid to a test case
        # verify
        assert new_game.is_valid(test_word) is False
        # teardown
        assert new_game.grid == list(test_grid) # Make sure the grid remained untouched
