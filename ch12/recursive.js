function printNumber(list, idx = 0) {
  if (idx >= list.length) return;

  console.log(list[idx]);

  printNumber(list, idx + 1);
}

printNumber([1, 2, 3, 4, 5]);