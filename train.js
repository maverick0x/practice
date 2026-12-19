function countVowels(string) {
    let count = 0;
    for (const i of string) {
        switch (i) {
            case "a":
                count++;
                break;
            case "e":
                count++;
                break;
            case "i":
                count++;
                break;
            case "o":
                count++;
                break;
            case "u":
                count++;
                break;
            default:
                break;
        }
    }
    return count;
}


console.log(countVowels("string"))