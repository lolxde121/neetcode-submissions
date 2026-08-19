class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let seens = new Map();

        for (let i = 0; i<nums.length ; i++){
            if(seens.has(nums[i])){
                return true
            }
            seens.set(nums[i], i);
        }

        return false
    }
}
