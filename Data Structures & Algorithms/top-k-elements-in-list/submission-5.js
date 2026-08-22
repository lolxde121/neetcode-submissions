class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number[]}
     */
    topKFrequent(nums, k) {
        let conteo = new Map();

        for(let i = 0; i < nums.length ; i++){
            if(conteo.has(nums[i])){
                conteo.get(nums[i]).push(nums[i])
            }else{
                conteo.set(nums[i],[nums[i]])
            }
        }
  
 // convertir a las cubetaas
  
        let bucketsList = []
        for(let i = 0; i <= nums.length; i++){
            bucketsList.push([])
        }

  // poder los numeros en las cubetas
        conteo.forEach((value, key) => {
            bucketsList[value.length].push(key)
        })

  // recorrer desde el final hacia el inicio para los k mas frecuentes
        let TopNums = []
        for(let i = bucketsList.length - 1; i >= 0; i--){
            if(bucketsList[i][0] !== undefined){
                TopNums.push(...bucketsList[i])  
            }
        }

        let newTop = []

        for(let i = 0; i < k; i++){
            newTop.push(Number(TopNums[i]))
        }

        return newTop
    }
}

