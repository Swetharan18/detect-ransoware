import express from 'express';
import { Request, Response } from 'express';
import { MyDataType } from './types/index';

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware setup
app.use(express.json());

// Sample route
app.get('/', (req: Request, res: Response) => {
    res.send('Welcome to my project!');
});

// Example of using a type from the types module
app.post('/data', (req: Request, res: Response) => {
    const data: MyDataType = req.body;
    // Process the data...
    res.status(201).send(data);
});

// Start the server
app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});