class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {
        let pivotS = [...strs]
        let groups = new Map(); 

        let sublist = [];
  
        for (let i = 0; i < pivotS.length; i++) {
            let currentWordSorted = pivotS[i].split("").sort().join("");
    
            if(groups.has(currentWordSorted)){
                groups.get(currentWordSorted).push(pivotS[i])
            }else{
                groups.set(currentWordSorted,[pivotS[i]])
            }
        }

        groups.forEach((key, value) => {
            sublist.push(key)
        })
        
        return sublist
  

    }
}
