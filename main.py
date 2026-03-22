import unittest
from Lab5_Classes import Numbers, ECG


class TestNumbers(unittest.TestCase):
    def setUp(self):
        self.numbers = Numbers()

    # 4.1 factorial()
    def test_factorial_zero(self):
        self.assertEqual(self.numbers.factorial(0), 1)

    def test_factorial_positive(self):
        self.assertEqual(self.numbers.factorial(5), 120)

    def test_factorial_one(self):
        self.assertEqual(self.numbers.factorial(1), 1)

    def test_factorial_negative_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.numbers.factorial(-3)

    # 4.2 addToSum() and subtractFromSum()
    def test_add_to_sum(self):
        self.numbers.addToSum(10)
        self.assertEqual(self.numbers.sum, 10)

    def test_subtract_from_sum(self):
        self.numbers.sum = 20
        self.numbers.subtractFromSum(5)
        self.assertEqual(self.numbers.sum, 15)

    def test_add_then_subtract(self):
        self.numbers.addToSum(10)
        self.numbers.subtractFromSum(4)
        self.assertEqual(self.numbers.sum, 6)

    # 4.3 stringOfNumber()
    def test_string_of_number_valid(self):
        self.assertEqual(self.numbers.stringOfNumber(3), "three")

    def test_string_of_number_zero(self):
        self.assertEqual(self.numbers.stringOfNumber(0), "zero")

    def test_string_of_number_type_error(self):
        with self.assertRaises(TypeError):
            self.numbers.stringOfNumber(2.5)

    def test_string_of_number_value_error(self):
        with self.assertRaises(ValueError):
            self.numbers.stringOfNumber(12)


class TestECG(unittest.TestCase):
    def setUp(self):
        self.ecg_obj = ECG()
        self.ecg = [0.1, 0.2, 1.2, 0.3, 0.1, 1.5, 0.2]

    # 5.1 detect_peaks()
    def test_detect_peaks_normal_case(self):
        self.assertEqual(self.ecg_obj.detect_peaks(self.ecg, 1.0), [2, 5])

    def test_detect_peaks_no_peaks(self):
        signal = [0.1, 0.2, 0.3, 0.2, 0.1]
        self.assertEqual(self.ecg_obj.detect_peaks(signal, 1.0), [])

    def test_detect_peaks_short_signal(self):
        signal = [1.0, 2.0]
        self.assertEqual(self.ecg_obj.detect_peaks(signal, 1.0), [])

    # 5.2 remove_baseline()
    def test_remove_baseline_mean_close_to_zero(self):
        result = self.ecg_obj.remove_baseline(self.ecg)
        avg = sum(result) / len(result)
        self.assertAlmostEqual(avg, 0.0, places=7)

    def test_remove_baseline_empty_raises(self):
        with self.assertRaises(ValueError):
            self.ecg_obj.remove_baseline([])

    # 5.3 normalize()
    def test_normalize_regular_signal(self):
        result = self.ecg_obj.normalize(self.ecg)
        expected = [x / 1.5 for x in self.ecg]
        self.assertEqual(result, expected)

    def test_normalize_zero_signal(self):
        signal = [0, 0, 0]
        self.assertEqual(self.ecg_obj.normalize(signal), [0, 0, 0])

    def test_normalize_empty_raises(self):
        with self.assertRaises(ValueError):
            self.ecg_obj.normalize([])

    # 6.1 count_peaks()
    def test_count_peaks_normal_case(self):
        self.assertEqual(self.ecg_obj.count_peaks(self.ecg, 1.0), 2)

    def test_count_peaks_no_peaks(self):
        signal = [0.1, 0.2, 0.3, 0.2, 0.1]
        self.assertEqual(self.ecg_obj.count_peaks(signal, 1.0), 0)

    def test_count_peaks_short_signal(self):
        signal = [1.0, 2.0]
        self.assertEqual(self.ecg_obj.count_peaks(signal, 1.0), 0)

    # 6.2 rr_intervals()
    def test_rr_intervals_normal_case(self):
        peaks = [2, 5, 9]
        fs = 2
        self.assertEqual(self.ecg_obj.rr_intervals(peaks, fs), [1.5, 2.0])

    def test_rr_intervals_one_peak(self):
        self.assertEqual(self.ecg_obj.rr_intervals([3], 2), [])

    def test_rr_intervals_invalid_fs(self):
        with self.assertRaises(ValueError):
            self.ecg_obj.rr_intervals([2, 5], 0)

    # 6.3 is_signal_valid()
    def test_is_signal_valid_true(self):
        self.assertTrue(self.ecg_obj.is_signal_valid([0.1, 1.2, 2, 3.5]))

    def test_is_signal_valid_not_list(self):
        self.assertFalse(self.ecg_obj.is_signal_valid("not a list"))

    def test_is_signal_valid_empty(self):
        self.assertFalse(self.ecg_obj.is_signal_valid([]))

    def test_is_signal_valid_non_numeric(self):
        self.assertFalse(self.ecg_obj.is_signal_valid([0.1, "bad", 2.0]))

    # 7 heart_rate()
    def test_heart_rate_normal_case(self):
        peaks = [2, 5, 9]
        fs = 2
        self.assertAlmostEqual(self.ecg_obj.heart_rate(peaks, fs), 60 / 1.75, places=7)

    def test_heart_rate_less_than_two_peaks(self):
        with self.assertRaises(ValueError):
            self.ecg_obj.heart_rate([3], 2)

    def test_heart_rate_invalid_peaks(self):
        with self.assertRaises(ValueError):
            self.ecg_obj.heart_rate("bad", 2)

    def test_heart_rate_invalid_fs(self):
        with self.assertRaises(ValueError):
            self.ecg_obj.heart_rate([2, 5], -1)


if __name__ == "__main__":
    unittest.main()