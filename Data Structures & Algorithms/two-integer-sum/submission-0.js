class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums, target) {
        let complements = new Map();
        let p = 0;

        for(let i = 0; i< nums.length; i++){
            p = target - nums[i];
            if(complements.has(p)){
                return [i,complements.get(p)].sort((a,b)=> a-b)
            }
            complements.set(nums[i],i)
        }
    }
}
