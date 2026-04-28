# 1) Save this as simpleasset.js:
'use strict';

const { Contract } = require('fabric-contract-api');

class SimpleAsset extends Contract {

    async InitLedger(ctx) {
        const assets = [
            { ID: '1', Name: 'Alice', Value: '100' },
            { ID: '2', Name: 'Bob', Value: '200' }
        ];

        for (const asset of assets) {
            asset.docType = 'asset';
            await ctx.stub.putState(asset.ID, Buffer.from(JSON.stringify(asset)));
        }
    }

    async CreateAsset(ctx, id, name, value) {
        const asset = {
            ID: id,
            Name: name,
            Value: value,
            docType: 'asset'
        };

        await ctx.stub.putState(id, Buffer.from(JSON.stringify(asset)));
        return JSON.stringify(asset);
    }

    async ReadAsset(ctx, id) {
        const assetBytes = await ctx.stub.getState(id);
        if (!assetBytes || assetBytes.length === 0) {
            throw new Error(`Asset ${id} does not exist`);
        }
        return assetBytes.toString();
    }

    async UpdateAsset(ctx, id, name, value) {
        const assetBytes = await ctx.stub.getState(id);
        if (!assetBytes || assetBytes.length === 0) {
            throw new Error(`Asset ${id} does not exist`);
        }

        const asset = JSON.parse(assetBytes.toString());
        asset.Name = name;
        asset.Value = value;

        await ctx.stub.putState(id, Buffer.from(JSON.stringify(asset)));
        return JSON.stringify(asset);
    }

    async DeleteAsset(ctx, id) {
        await ctx.stub.deleteState(id);
        return `Asset ${id} deleted`;
    }
}

module.exports = SimpleAsset;


# 2) Install package
npm init -y
npm install fabric-contract-api


# 3) Example usage in Fabric test network
./network.sh up createChannel -ca
./network.sh deployCC -ccn simpleasset -ccp ../chaincode/simpleasset/javascript -ccl javascript