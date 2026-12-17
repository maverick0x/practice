function findDoublers(string) {
    let count = 0;
    for (let i = 1; i < string.length; i++) {
        if (string[count] === string[i]) {
            return true
        }
        count++
    }
    return false
};

console.log(findDoublers("heloo"));