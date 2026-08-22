class Solution {
    /**
     * @param {string[]} strs
     * @returns {string}
     */
    encode(strs) {
        let JSONwords = JSON.stringify({...strs})
        return JSONwords
    }

    /**
     * @param {string} str
     * @returns {string[]}
     */
    decode(str) {
        let decodeArray = []
        let arrayWords = Object.entries(JSON.parse(str))

        for(let i = 0; i < arrayWords.length; i++){
            decodeArray.push(arrayWords[i][1])
        }
        return decodeArray
    }
}
