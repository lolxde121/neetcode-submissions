class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        let sArr = [...s]
        let tArr = [...t]

        sArr.sort()
        tArr.sort()

        sArr = sArr.join("");
        tArr = tArr.join("");

        return sArr === tArr
    }
}
