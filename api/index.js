const { handleVercelRequest } = require('../server');

module.exports = (req, res) => {
    return handleVercelRequest(req, res);
};
